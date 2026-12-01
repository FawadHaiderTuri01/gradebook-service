import json
from urllib.request import Request, urlopen
import threading
from http.server import HTTPServer
from urllib.request import urlopen

import pytest

import gradebook


@pytest.fixture
def http_server(loaded):
    server = HTTPServer(("127.0.0.1", 0), gradebook.Handler)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()

    yield f"http://127.0.0.1:{server.server_port}"

    server.shutdown()
    thread.join()
    server.server_close()


@pytest.mark.parametrize(
    "path",
    [
        "/students/S1",
        "/students/S1/",
        "/students/S1?format=json",
    ],
)
def test_get_student_urls_return_200(http_server, path):
    with urlopen(f"{http_server}{path}") as response:
        assert response.status == 200

def test_body_that_is_not_utf8_is_a_bad_request(http_server):
    import urllib.error
    from urllib.request import Request, urlopen

    request = Request(
        f"{http_server}/students",
        data=b"\x80\x81\x82",
        method="POST",
    )

    with pytest.raises(urllib.error.HTTPError) as error:
        urlopen(request)

    assert error.value.code == 400

def test_report_lists_students_and_percentages_in_insertion_order(http_server, monkeypatch):
    monkeypatch.setattr(
        gradebook,
        "STATE",
        {"students": {}, "assessments": {}, "marks": []},
    )
    def send(path, data):
        request = Request(
            f"{http_server}{path}",
            data=json.dumps(data).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(request) as response:
            return response.status

    assert send(
        "/students",
        {"id": "S2", "name": "Bilal"},
    ) == 201

    assert send(
        "/students",
        {"id": "S1", "name": "Ayesha"},
    ) == 201

    assert send(
        "/assessments",
        {"id": "A1", "title": "Quiz 1", "weight": 10, "total": 20},
    ) == 201

    assert send(
        "/marks",
        {"student": "S2", "assessment": "A1", "score": 15},
    ) == 200

    with urlopen(f"{http_server}/report") as response:
        assert response.status == 200
        report = json.loads(response.read())

    assert report == [
        {"id": "S2", "name": "Bilal", "pct": "7.5"},
        {"id": "S1", "name": "Ayesha", "pct": "0"},
    ]
