import json
import argparse

parser = argparse.ArgumentParser(prog='stack_parser')

parser.add_argument(
    '-f', '--filename', help='File to be parsed to get stack details')

args = parser.parse_args()

filename = args.filename

f = open(filename, "r")
stackData = f.read()
f.close()

stackData = json.loads(stackData)

stackDetails = {
    "STACK_NAME": "shubham",
    "CLOUD": stackData["spec"]["cloud"],
    "REGION": stackData["spec"]["region"],
    "CM_INSTANCE_TYPE": stackData["spec"]["clusterMaster"]["instanceType"],
    "SH_INSTANCE_TYPE": stackData["spec"]["searchHeads"][0]["instanceType"],
    "IDX_INSTANCE_TYPE": stackData["spec"]["indexerCluster"]["instanceType"],
    "IDX_INSTANCE_TYPE": stackData["spec"]["indexerCluster"]["instanceType"],
    "IDX_COUNT": stackData["spec"]["indexerCluster"]["count"],
    "TERMINATION_STATUS": stackData.get("termination_status")
}

envFile = open("build.env", "a")

for key, val in stackDetails.items():
    envFile.write(f"{key}={val}\n")

envFile.close()
