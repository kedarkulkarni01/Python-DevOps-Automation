#!/usr/bin/env python3
"""List EC2 instances in a region using the caller's configured AWS credentials."""
import argparse
import boto3

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--region", default="ap-south-1")
    args = parser.parse_args()
    ec2 = boto3.client("ec2", region_name=args.region)
    paginator = ec2.get_paginator("describe_instances")
    print("INSTANCE_ID\tSTATE\tTYPE\tNAME")
    for page in paginator.paginate():
        for reservation in page.get("Reservations", []):
            for instance in reservation.get("Instances", []):
                name = next((tag["Value"] for tag in instance.get("Tags", []) if tag["Key"] == "Name"), "")
                print(f'{instance["InstanceId"]}\t{instance["State"]["Name"]}\t{instance["InstanceType"]}\t{name}')

if __name__ == "__main__":
    main()
