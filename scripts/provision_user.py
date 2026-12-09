import os

import boto3


EMPLOYEE = {
    "id": 1001,
    "name": "Jamie Test",
    "email": "jamie.test@example.com",
    "role": "HR",
}

GROUPS_BY_ROLE = {"HR": "CS3-App-HR"}


def provision_user(cognito, pool_id, employee):
    username = f"cs3-employee-{employee['id']}"
    group_name = GROUPS_BY_ROLE[employee["role"]]
    user = {"UserPoolId": pool_id, "Username": username}

    try:
        cognito.admin_get_user(**user)
    except cognito.exceptions.UserNotFoundException:
        cognito.admin_create_user(
            **user,
            UserAttributes=[
                {"Name": "name", "Value": employee["name"]},
                {"Name": "email", "Value": employee["email"]},
            ],
            MessageAction="SUPPRESS",
        )
        print(f"{username}: account created")
    else:
        print(f"{username}: account already exists")

    paginator = cognito.get_paginator("admin_list_groups_for_user")
    groups = {
        group["GroupName"]
        for page in paginator.paginate(**user)
        for group in page["Groups"]
    }

    if group_name in groups:
        print(f"{username}: already a member of {group_name}")
    else:
        cognito.admin_add_user_to_group(**user, GroupName=group_name)
        print(f"{username}: added to {group_name}")


if __name__ == "__main__":
    client = boto3.client("cognito-idp", region_name="eu-central-1")
    provision_user(client, os.environ["COGNITO_USER_POOL_ID"], EMPLOYEE)