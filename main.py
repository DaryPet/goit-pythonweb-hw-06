import argparse
import asyncio
from typing import Any, Callable, Awaitable

from logger_config import get_logger
from database.db import SessionLocal
from seeds.seed import seed as run_seed
from selects import my_select as sel

logger = get_logger(__name__)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="HW06 async runner")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("seed", help="Fill database with fake data")

    def add_sel(name: str, *req_int_args: str) -> None:
        sp = sub.add_parser(name, help=name)
        for a in req_int_args:
            sp.add_argument(f"--{a}", type=int, required=True)

    add_sel("select1")
    add_sel("select2", "subject_id")
    add_sel("select3", "subject_id")
    add_sel("select4")
    add_sel("select5", "teacher_id")
    add_sel("select6", "group_id")
    add_sel("select7", "group_id", "subject_id")
    add_sel("select8", "teacher_id")
    add_sel("select9", "student_id")
    add_sel("select10", "student_id", "teacher_id")

    return p


async def run_select(action: str, args: argparse.Namespace) -> None:
    fn_map: dict[str, Callable[..., Awaitable[Any]]] = {
        "select1": sel.select_1,
        "select2": sel.select_2,
        "select3": sel.select_3,
        "select4": sel.select_4,
        "select5": sel.select_5,
        "select6": sel.select_6,
        "select7": sel.select_7,
        "select8": sel.select_8,
        "select9": sel.select_9,
        "select10": sel.select_10,
    }

    async with SessionLocal() as session:
        fn = fn_map[action]
        params: dict[str, Any] = {}
        for key in ("subject_id", "teacher_id", "group_id", "student_id"):
            v = getattr(args, key, None)
            if v is not None:
                params[key] = v

        result = await fn(session, **params) if params else await fn(session)

        if isinstance(result, list):
            logger.info("rows=%s", len(result))
            for row in result:
                logger.info("%s", row)
        else:
            logger.info("%s", result)


async def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.cmd == "seed":
        await run_seed()
        logger.info("Seeding done.")
        return

    await run_select(args.cmd, args)


if __name__ == "__main__":
    asyncio.run(main())
