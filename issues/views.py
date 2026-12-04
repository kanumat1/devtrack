import json
from pathlib import Path
from django.conf import settings
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import CriticalIssue, Issue, LowPriorityIssue, Reporter

FILES = Path(settings.BASE_DIR) / "issues" / "files"


def read_json(filename):
    with open(FILES / filename, "r", encoding="utf-8") as file:
        return json.load(file)


def write_json(filename, data):
    with open(FILES / filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def next_id(items):
    if not items:
        return 1

    largest_id = 0
    for item in items:
        if item["id"] > largest_id:
            largest_id = item["id"]

    return largest_id + 1


def find_by_id(items, item_id):
    for item in items:
        if item["id"] == item_id:
            return item

    return None


def error(message, code=400):
    return Response({"error": message}, status=code)


@api_view(["POST"])
def createReporter(request):
    data = request.data
    reporter = Reporter(None, data.get("name"), data.get("email"), data.get("team"))
    try:
        reporter.validate()
    except (TypeError, ValueError) as exc:
        return error(str(exc))
    reporters = read_json("reporters.json")
    reporter.id = next_id(reporters)
    reporters.append(reporter.to_dict())
    write_json("reporters.json", reporters)
    return Response(reporter.to_dict(), status=status.HTTP_201_CREATED)


@api_view(["GET"])
def getReporters(request):
    return Response(read_json("reporters.json"))


@api_view(["GET"])
def getReportersById(request, reporter_id):
    record = find_by_id(read_json("reporters.json"), reporter_id)
    if record is None:
        return Response({"detail": "Reporter not found"}, status=404)
    return Response(record)


@api_view(["POST"])
def createIssue(request):
    data = request.data
    try:
        issue_data = (
            None,
            data.get("title"),
            data.get("description"),
            data.get("status"),
            data.get("priority"),
            int(data.get("reporter_id")),
        )
        if data.get("priority") == "critical":
            issue = CriticalIssue(*issue_data)
        elif data.get("priority") == "low":
            issue = LowPriorityIssue(*issue_data)
        else:
            issue = Issue(*issue_data)
        issue.validate()
    except (TypeError, ValueError) as exc:
        return error(str(exc))
    if not find_by_id(read_json("reporters.json"), issue.reporter_id):
        return error("Reporter not found")
    issues = read_json("issues.json")
    issue.id = next_id(issues)
    issues.append(issue.to_dict())
    write_json("issues.json", issues)
    response_data = issue.to_dict()
    response_data["message"] = issue.describe()
    return Response(response_data, status=status.HTTP_201_CREATED)


@api_view(["GET"])
def getAllIssues(request):
    return Response(read_json("issues.json"))


@api_view(["GET"])
def getIssueById(request, issue_id):
    record = find_by_id(read_json("issues.json"), issue_id)
    if record is None:
        return Response({"detail": "Issue not found"}, status=404)
    return Response(record)


@api_view(["GET"])
def getIssuesbyStatus(request, issue_status):
    issues = [item for item in read_json("issues.json") if item["status"] == issue_status]
    return Response(issues)


