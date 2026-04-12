from __future__ import annotations

import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
from app.crew.workflow import run_workflow


def main() -> None:
    run_workflow()


if __name__ == "__main__":
    main()

