from flask import Flask, request, jsonify
import pynvim
import logging

logging.basicConfig(level=logging.INFO)

app = Flask(__name__)

def connect_nvim(port):
    """
    Connect to a running Neovim TCP server on localhost at the given port.
    """
    try:
        nvim = pynvim.attach("tcp", address="host.docker.internal", port=int(port))
        return nvim, None
    except Exception as e:
        return None, str(e)

@app.route("/eval", methods=["POST"])
def eval_expr():
    expr = request.json.get("expr")
    port = request.args.get("port")
    if not expr:
        return jsonify({"error": "No expr provided"}), 400
    if not port:
        return jsonify({"error": "No port provided"}), 400

    nvim, err = connect_nvim(port)
    if err:
        return jsonify({"error": f"Failed to connect to Neovim: {err}"}), 500

    try:
        result = nvim.eval(expr)
        return jsonify({"result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        nvim.close()

@app.route("/cmd", methods=["GET"])
def run_cmd():
    cmd = request.args.get("cmd")
    port = request.args.get("nvimPort")
    if not cmd:
        logging.warning("No cmd provided in request")
        return jsonify({"error": "No cmd provided"}), 400
    if not port:
        logging.warning("No nvimPort provided in request")
        return jsonify({"error": "No nvimPort provided"}), 400

    nvim, err = connect_nvim(port)
    if err:
        return jsonify({"error": f"Failed to connect to Neovim: {err}"}), 500

    try:
        nvim.command(cmd)
        return jsonify({"status": "ok"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        nvim.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3007, debug=True)
