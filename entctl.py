import argparse
from git import Repo
import pycurl
from io import BytesIO
import json
import base64

parser = argparse.ArgumentParser(
    prog='entctl',
    description='Entctl tool is used for performing operation on stack from definition files. Please refer to the below options for performing stack operations',
    epilog='entctl tool stands for enterprise ctl. Being run in enterprise it spins up your cloud environment within minutes')

parser.add_argument('-f', '--filename',
                    help='stack definition file to be used')
parser.add_argument(
    '-a', '--action', help='action to be performed create, update or delete stack')
parser.add_argument(
    '-o', '--output', help='output stack definition to the console')
parser.add_argument(
    '-s', '--stack', help='stack name to be used')
parser.add_argument('-v', '--verbose', action='store_true')

args = parser.parse_args()

filename = args.filename
action = args.action
output = args.output
stackname = args.stack

repo_url = "https://gitlab.com/thapliyalshubham8-group/stack-automation.git"


headers = [
    "PRIVATE-TOKEN: glpat-LYadRr85SJYSZO-HMPPCcm86MQp1Omdrb3BvCw.01.120a7s5rv",
    "Content-Type: application/json"
]

buffer = BytesIO()
c = pycurl.Curl()


if action == "get":
    c.setopt(
        c.URL, f'https://gitlab.com/api/v4/projects/72554803/repository/files/stacks%2F{stackname}.json/raw?ref=main')
    c.setopt(c.WRITEDATA, buffer)
    c.setopt(c.HTTPHEADER, headers)
    c.perform()
    status_code = c.getinfo(pycurl.RESPONSE_CODE)
    c.close()

    stackInfo = buffer.getvalue().decode('utf-8')
    if status_code == 200:
        print(stackInfo)


elif action == "create":
    stackfile = open(filename, "r")
    stackData = stackfile.read()
    stackfile.close()

    data = {
        "branch": "main",
        "author_name": "Shubham Thapliyal",
        "content": stackData,
        "commit_message": "Created the new stack for you!"
    }

    c.setopt(
        c.URL, f'https://gitlab.com/api/v4/projects/72554803/repository/files/stacks%2F{stackname}.json')
    c.setopt(c.POSTFIELDS, json.dumps(data))
    c.setopt(c.HTTPHEADER, headers)
    c.setopt(c.WRITEDATA, buffer)

    c.perform()
    status_code = c.getinfo(pycurl.RESPONSE_CODE)
    c.close()

    if status_code == 201:
        print("Stack creation request has been submitted successfully")


elif action == "delete":
    stackfile = open(filename, "r")
    stackData = stackfile.read()
    stackfile.close()
    stackData = json.loads(stackData)
    stackData["termination_status"] = "True"
    stackData = json.dumps(stackData, indent=2)
    
    data = {
        "branch": "main",
        "author_name": "Shubham Thapliyal",
        "content": stackData,
        "commit_message": "Deleted your stack",
    }

    c.setopt(
        c.URL, f'https://gitlab.com/api/v4/projects/72554803/repository/files/stacks%2F{stackname}.json')
    c.setopt(c.POSTFIELDS, json.dumps(data))
    c.setopt(c.HTTPHEADER, headers)
    c.setopt(c.WRITEDATA, buffer)
    c.setopt(c.CUSTOMREQUEST, "PUT")

    c.perform()
    status_code = c.getinfo(pycurl.RESPONSE_CODE)
    c.close()

    if status_code == 200:
        print("Stack deletion has been initiated")
