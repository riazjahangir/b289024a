# I wrote this to be functional, not pretty

import hmac
import json
import os
import sys
import requests
from datetime import datetime, timezone


def payload(name, email, profile, run_id):
    data = dict(
        action_run_link=f"https://github.com/riazjahangir/b289024a/actions/runs/{run_id}",
        email=email,
        name=name,
        repository_link="https://github.com/riazjahangir/b289024a",
        resume_link=profile,
        timestamp=datetime.now(timezone.utc).isoformat(),
    )

    return json.dumps(data, sort_keys=True, separators=(",", ":"))


if __name__ == "__main__":
    print(sys.argv)
    name, email, profile, url, run_id = sys.argv[1:]
    SECRET = os.environ["SECRET"]

    data = payload(name, email, profile, run_id)
    hmac_obj = hmac.new(
        SECRET.encode("utf-8"), msg=data.encode("utf-8"), digestmod="sha256"
    )
    print(data)
    print(hmac_obj.hexdigest())

    r = requests.post(
        url,
        data=data,
        headers={"X-Signature-256": f"sha256={hmac_obj.hexdigest()}"},
    )

    print(r.json())
