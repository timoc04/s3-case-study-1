import argparse
import os

import boto3


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("employee_id", type=int)
    args = parser.parse_args()

    username = f"cs3-employee-{args.employee_id}"
    user = {
        "UserPoolId": os.environ["COGNITO_USER_POOL_ID"],
        "Username": username,
    }
    cognito = boto3.client("cognito-idp", region_name="eu-central-1")

    try:
        account = cognito.admin_get_user(**user)
    except cognito.exceptions.UserNotFoundException:
        raise SystemExit(f"{username}: account not found")

    if account["Enabled"]:
        cognito.admin_disable_user(**user)
        print(f"{username}: account disabled")
    else:
        print(f"{username}: account already disabled")


if __name__ == "__main__":
    main()