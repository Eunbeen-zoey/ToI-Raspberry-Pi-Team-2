from flask import Flask, jsonify, render_template, request
from blockchain import Blockchain

app = Flask(__name__)


def get_bc():
    # 요청마다 chain.json을 새로 읽음 → 파일을 조작하면 바로 탐지됨
    return Blockchain()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chain")
def chain():
    return jsonify(get_bc().get_chain_info())


@app.route("/buy", methods=["POST"])
def buy():
    d = request.get_json(silent=True) or {}
    ok, result = get_bc().issue_ticket(d.get("user_id"), d.get("show_id", "show1"))
    if ok:
        return jsonify(ok=True, ticket_id=result, reason=f"{result} 발급 완료")
    return jsonify(ok=False, reason=result)


@app.route("/transfer", methods=["POST"])
def transfer():
    d = request.get_json(silent=True) or {}
    ok, reason = get_bc().transfer_ticket(
        d.get("ticket_id"), d.get("from"), d.get("to"), d.get("price"))
    return jsonify(ok=ok, reason=reason)


@app.route("/enter", methods=["POST"])
def enter():
    d = request.get_json(silent=True) or {}
    ok, reason = get_bc().use_ticket(d.get("user_id"))
    return jsonify(ok=ok, reason=reason)


@app.route("/reset", methods=["POST"])
def reset():
    get_bc().reset()
    return jsonify(ok=True, reason="체인 초기화 완료")


if __name__ == "__main__":
    # host="0.0.0.0": 같은 와이파이의 라즈베리파이에서도 접속 가능
    app.run(host="0.0.0.0", port=5000, debug=True)