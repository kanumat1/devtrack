from django.urls import path

from . import views


urlpatterns = [
    path("reporters/", views.getReporters, name="reporters-list"),
    path("reporters/create/", views.createReporter, name="reporter-create"),
    path("reporters/<int:reporter_id>/", views.getReportersById, name="reporter-detail"),
    path("issues/", views.getAllIssues, name="issues-list"),
    path("issues/create/", views.createIssue, name="issue-create"),
    path("issues/<int:issue_id>/", views.getIssueById, name="issue-detail"),
    path("issues/status/<str:issue_status>/", views.getIssuesbyStatus, name="issues-by-status"),
]
