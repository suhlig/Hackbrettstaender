#!/usr/bin/env python3
"""Remove every trace of one project from Zed's local history.

Run with Zed closed. Without --apply it only reports what it would remove.

    python3 tools/purge_zed_history.py                 # dry run, current project
    python3 tools/purge_zed_history.py --apply         # remove (backs up first)
    python3 tools/purge_zed_history.py --project /path # another project

What it removes:
  * threads.db: every agent thread whose folder_paths is the project (or a
    subdirectory of it), plus all threads forked from them.
  * db/0-stable/db.sqlite: the project's workspace rows (panes, items, open
    editors and their buffers, image previews, markdown previews, terminal
    state, recent navigation, bookmarks, folds, selections, toolchains, ...),
    sidebar_threads / sidebar_terminal_threads entries, and scoped_kv_store
    rows that point at the project path, a deleted thread, or the workspace.
  * Zed.log / telemetry.log: lines mentioning the project path or a deleted
    thread id.

Deleted pages are overwritten and the databases rebuilt (secure_delete +
VACUUM + WAL truncation), so the data is not left in free pages or the WAL.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sqlite3
import subprocess
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

ZED_DIR = Path.home() / "Library/Application Support/Zed"
THREADS_DB = ZED_DIR / "threads" / "threads.db"
STABLE_DB = ZED_DIR / "db" / "0-stable" / "db.sqlite"
GLOBAL_DB = ZED_DIR / "db" / "0-global" / "db.sqlite"
LOG_DIRS = [Path.home() / "Library/Logs/Zed"]
BACKUP_ROOT = ZED_DIR / "purge-backups"


def norm(text: str) -> str:
    return unicodedata.normalize("NFC", text).rstrip("/")


def roots_for(project: Path) -> set[str]:
    roots = {norm(str(project.absolute()))}
    try:
        roots.add(norm(str(project.resolve())))
    except OSError:
        pass
    return roots


def path_matches(value: str | None, roots: set[str]) -> bool:
    if not value:
        return False
    for raw in value.replace("\r", "\n").split("\n"):
        entry = raw.strip()
        if not entry:
            continue
        n = norm(entry)
        for root in roots:
            if n == root or n.startswith(root + os.sep):
                return True
    return False


def contains_project(text: str | None, roots: set[str]) -> bool:
    if not text:
        return False
    n = unicodedata.normalize("NFC", text)
    return any(root in n for root in roots)


def zed_running() -> bool:
    probes = [
        ["pgrep", "-x", "Zed"],
        ["pgrep", "-f", "Zed.app/Contents/MacOS"],
    ]
    for probe in probes:
        try:
            if subprocess.run(probe, capture_output=True).returncode == 0:
                return True
        except FileNotFoundError:
            continue
    return False


def backup(paths: list[Path]) -> Path:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = BACKUP_ROOT / f"zed-purge-{stamp}"
    for src in paths:
        if not src.exists():
            continue
        target = dest / src.relative_to(ZED_DIR)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)
        for suffix in ("-wal", "-shm"):
            side = src.with_name(src.name + suffix)
            if side.exists():
                shutil.copy2(side, target.with_name(target.name + suffix))
    return dest


def thread_ids_to_purge(con: sqlite3.Connection, roots: set[str]) -> list[str]:
    rows = con.execute("SELECT id, parent_id, folder_paths FROM threads").fetchall()
    ids = {tid for tid, _, fp in rows if path_matches(fp, roots)}
    changed = True
    while changed:
        changed = False
        for tid, parent, _ in rows:
            if parent in ids and tid not in ids:
                ids.add(tid)
                changed = True
    return sorted(ids)


def workspace_ids_to_purge(con: sqlite3.Connection, roots: set[str]) -> list[int]:
    rows = con.execute(
        "SELECT workspace_id, paths, identity_paths FROM workspaces"
    ).fetchall()
    return sorted(
        wid
        for wid, paths, identity in rows
        if path_matches(paths, roots) or path_matches(identity, roots)
    )


def tables_with_workspace_id(con: sqlite3.Connection) -> list[str]:
    out = []
    for (name,) in con.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ):
        cols = [c[1] for c in con.execute(f"PRAGMA table_info({name})")]
        if "workspace_id" in cols:
            out.append(name)
    return out


def tables_without_workspace_fk(con: sqlite3.Connection) -> list[str]:
    out = []
    for name in tables_with_workspace_id(con):
        fks = con.execute(f"PRAGMA foreign_key_list({name})").fetchall()
        if not any(fk[2] == "workspaces" for fk in fks):
            out.append(name)
    return out


def id_variants(ids: list[str]) -> list[str]:
    variants: set[str] = set()
    for tid in ids:
        variants.add(tid)
        variants.add(tid.replace("-", ""))
    return sorted(variants)


def stable_table_columns(con: sqlite3.Connection, table: str) -> list[str]:
    return [c[1] for c in con.execute(f"PRAGMA table_info({table})")]


def purge_threads(roots: set[str], apply: bool) -> tuple[dict, list[str]]:
    if not THREADS_DB.exists():
        print(f"threads database not found: {THREADS_DB}")
        return {"threads": 0}, []
    if apply:
        con = sqlite3.connect(THREADS_DB)
        con.execute("PRAGMA secure_delete=ON")
    else:
        con = sqlite3.connect(f"file:{THREADS_DB}?mode=ro", uri=True)
    try:
        ids = thread_ids_to_purge(con, roots)
        rows = {}
        if ids:
            q = ",".join("?" for _ in ids)
            rows = dict(
                con.execute(f"SELECT id, summary FROM threads WHERE id IN ({q})", ids)
            )
        print(f"threads.db: {len(ids)} thread(s) to remove")
        for tid in ids[:20]:
            summary = (rows.get(tid) or "").replace("\n", " ")[:70]
            print(f"  - {tid}  {summary}")
        if len(ids) > 20:
            print(f"  ... and {len(ids) - 20} more")
        if apply and ids:
            q = ",".join("?" for _ in ids)
            con.executemany(
                "DELETE FROM threads WHERE id = ?", [(tid,) for tid in ids]
            )
            con.commit()
            con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
            con.execute("VACUUM")
            con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        return {"threads": len(ids)}, ids
    finally:
        con.close()
        if apply:
            for suffix in ("-wal", "-shm"):
                side = THREADS_DB.with_name(THREADS_DB.name + suffix)
                if side.exists():
                    side.unlink()


def purge_stable(
    roots: set[str], thread_ids: list[str], apply: bool
) -> dict:
    counts: dict[str, int] = {}
    if not STABLE_DB.exists():
        print(f"stable database not found: {STABLE_DB}")
        return counts
    if apply:
        con = sqlite3.connect(STABLE_DB)
        con.execute("PRAGMA secure_delete=ON")
        con.execute("PRAGMA foreign_keys=ON")
    else:
        con = sqlite3.connect(f"file:{STABLE_DB}?mode=ro", uri=True)
    try:
        variants = id_variants(thread_ids)
        ws_ids = workspace_ids_to_purge(con, roots)

        # sidebar_threads: project folders or any removed thread/session id
        sidebar_rows = con.execute(
            "SELECT thread_id, session_id, title, folder_paths FROM sidebar_threads"
        ).fetchall()
        sidebar_ids = []
        for tid_blob, session_id, title, fps in sidebar_rows:
            hexid = tid_blob.hex() if isinstance(tid_blob, (bytes, bytearray)) else None
            if (
                path_matches(fps, roots)
                or (session_id and session_id in variants)
                or (hexid and hexid in variants)
            ):
                sidebar_ids.append(tid_blob)
        counts["sidebar_threads"] = len(sidebar_ids)

        # sidebar_terminal_threads
        term_ids = [
            row[0]
            for row in con.execute(
                "SELECT terminal_id, folder_paths FROM sidebar_terminal_threads"
            ).fetchall()
            if path_matches(row[1], roots)
        ]
        counts["sidebar_terminal_threads"] = len(term_ids)

        # scoped_kv_store: project path, removed thread ids, or workspace agent panel
        kv_keys = []
        for ns, key, value in con.execute(
            "SELECT namespace, key, value FROM scoped_kv_store"
        ).fetchall():
            hit = contains_project(value, roots)
            if not hit and variants:
                hit = any(v in value for v in variants)
            if not hit and key in variants:
                hit = True
            if not hit and ns == "agent_panel" and key in {str(w) for w in ws_ids}:
                hit = True
            if hit:
                kv_keys.append((ns, key))
        counts["scoped_kv_store"] = len(kv_keys)

        # tables with a workspace_id that lack a cascading FK
        ws_table_counts: dict[str, int] = {}
        for table in tables_without_workspace_fk(con):
            if not ws_ids:
                continue
            q = ",".join("?" for _ in ws_ids)
            n = con.execute(
                f"SELECT count(*) FROM {table} WHERE workspace_id IN ({q})", ws_ids
            ).fetchone()[0]
            if n:
                ws_table_counts[table] = n
        counts.update(ws_table_counts)

        # path-addressed rows in other workspaces
        path_targets = [
            ("editors", "path"),
            ("editors", "buffer_path"),
            ("image_viewers", "image_path"),
            ("markdown_previews", "abs_path"),
            ("recent_navigation_history", "path"),
            ("terminals", "working_directory"),
            ("toolchains", "worktree_root_path"),
        ]
        path_counts: dict[str, int] = {}
        for table, col in path_targets:
            rows = con.execute(f"SELECT rowid, CAST({col} AS TEXT) FROM {table}").fetchall()
            hits = [rowid for rowid, text in rows if path_matches(text, roots)]
            if hits:
                path_counts[f"{table}.{col}"] = len(hits)
        counts.update(path_counts)

        # workspace rows themselves; the rest follows by ON DELETE CASCADE
        counts["workspaces"] = len(ws_ids)

        print(f"db/0-stable/db.sqlite: workspace(s) {ws_ids or '[]'}")
        for name, n in sorted(counts.items()):
            if n:
                print(f"  - {name}: {n}")

        if not apply:
            return counts

        # --- apply ---
        if sidebar_ids:
            con.executemany(
                "DELETE FROM sidebar_threads WHERE thread_id = ?",
                [(tid,) for tid in sidebar_ids],
            )
        if term_ids:
            con.executemany(
                "DELETE FROM sidebar_terminal_threads WHERE terminal_id = ?",
                [(tid,) for tid in term_ids],
            )
        if kv_keys:
            con.executemany(
                "DELETE FROM scoped_kv_store WHERE namespace = ? AND key = ?", kv_keys
            )
        if ws_ids:
            q = ",".join("?" for _ in ws_ids)
            for table in tables_without_workspace_fk(con):
                con.execute(
                    f"DELETE FROM {table} WHERE workspace_id IN ({q})", ws_ids
                )
        for table, col in path_targets:
            rows = con.execute(f"SELECT rowid, CAST({col} AS TEXT) FROM {table}").fetchall()
            hits = [rowid for rowid, text in rows if path_matches(text, roots)]
            if hits:
                con.executemany(
                    f"DELETE FROM {table} WHERE rowid = ?", [(r,) for r in hits]
                )
        if ws_ids:
            con.executemany(
                "DELETE FROM workspaces WHERE workspace_id = ?",
                [(w,) for w in ws_ids],
            )
        con.commit()
        con.execute("PRAGMA foreign_keys=OFF")
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        con.execute("VACUUM")
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        return counts
    finally:
        con.close()
        if apply:
            for suffix in ("-wal", "-shm"):
                side = STABLE_DB.with_name(STABLE_DB.name + suffix)
                if side.exists():
                    side.unlink()


def purge_logs(
    roots: set[str], thread_ids: list[str], apply: bool
) -> dict:
    counts: dict[str, int] = {}
    variants = id_variants(thread_ids)
    for log_dir in LOG_DIRS:
        if not log_dir.exists():
            continue
        for log in sorted(log_dir.glob("*.log")):
            try:
                text = log.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            lines = text.splitlines(keepends=True)
            kept = [
                line
                for line in lines
                if not contains_project(line, roots)
                and not any(v in line for v in variants)
            ]
            removed = len(lines) - len(kept)
            if removed:
                counts[str(log)] = removed
                print(f"{log}: {removed} line(s) mention the project")
                if apply:
                    tmp = log.with_name(log.name + ".purge-tmp")
                    tmp.write_text("".join(kept), encoding="utf-8")
                    shutil.copymode(log, tmp)
                    tmp.replace(log)
    return counts


def verify(roots: set[str], thread_ids: list[str]) -> int:
    remaining = 0
    variants = id_variants(thread_ids)
    if THREADS_DB.exists():
        con = sqlite3.connect(f"file:{THREADS_DB}?mode=ro", uri=True)
        try:
            left = [
                row[0]
                for row in con.execute("SELECT id, folder_paths FROM threads")
                if path_matches(row[1], roots) or row[0] in variants
            ]
            if left:
                remaining += len(left)
                print(f"WARNING: {len(left)} thread(s) still match in threads.db")
        finally:
            con.close()
    if STABLE_DB.exists():
        con = sqlite3.connect(f"file:{STABLE_DB}?mode=ro", uri=True)
        try:
            for table, col in [
                ("sidebar_threads", "folder_paths"),
                ("sidebar_terminal_threads", "folder_paths"),
            ]:
                for row in con.execute(f"SELECT {col} FROM {table}"):
                    if path_matches(row[0], roots):
                        remaining += 1
                        print(f"WARNING: {table} still has a project row")
            for ns, key, value in con.execute(
                "SELECT namespace, key, value FROM scoped_kv_store"
            ):
                if contains_project(value, roots) or any(
                    v in value for v in variants
                ):
                    remaining += 1
                    print(f"WARNING: scoped_kv_store {ns}/{key} still matches")
        finally:
            con.close()
    for log_dir in LOG_DIRS:
        if not log_dir.exists():
            continue
        for log in log_dir.glob("*.log"):
            text = log.read_text(encoding="utf-8", errors="replace")
            if contains_project(text, roots) or any(v in text for v in variants):
                remaining += 1
                print(f"WARNING: {log} still mentions the project")
    return remaining


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--project",
        default=os.getcwd(),
        help="project directory (default: current directory)",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="actually delete; without it only report",
    )
    parser.add_argument(
        "--no-backup",
        action="store_true",
        help="skip the backup copy before applying",
    )
    parser.add_argument(
        "--skip-logs",
        action="store_true",
        help="do not touch Zed.log / telemetry.log",
    )
    args = parser.parse_args()

    project = Path(args.project).expanduser()
    if not project.exists():
        print(f"project not found: {project}", file=sys.stderr)
        return 2
    roots = roots_for(project)

    if zed_running():
        print(
            "Zed appears to be running. Quit Zed completely and rerun.",
            file=sys.stderr,
        )
        return 1

    mode = "APPLY" if args.apply else "DRY RUN"
    print(f"{mode}: project roots: {', '.join(sorted(roots))}")
    print()

    if args.apply and not args.no_backup:
        dbs = [THREADS_DB, STABLE_DB, GLOBAL_DB]
        dest = backup(dbs)
        print(f"backup written to: {dest}")

    _, thread_ids = purge_threads(roots, args.apply)
    purge_stable(roots, thread_ids, args.apply)
    if not args.skip_logs:
        purge_logs(roots, thread_ids, args.apply)

    print()
    if args.apply:
        remaining = verify(roots, thread_ids)
        if remaining == 0:
            print("verify: no remaining references found.")
        else:
            print(f"verify: {remaining} reference(s) remain, see warnings above.")
        print("Done. Zed rebuilds its -wal/-shm files on next start.")
    else:
        print("Dry run only. Rerun with --apply to remove these.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
