
from flask import Flask, render_template, request, jsonify
import subprocess
import re

app = Flask(__name__)

#validate ipv4 address

def valid_ip(ip):
  pattern = re.compile(r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$")
  return pattern.match(ip)
  

@app.route("/")
def index():
  return render_template("index.html")

@app.route("/scan", methods= ["POST"])
def scan():
  data = request.get_json()
  target_ip= data.get("ip")

  if not target_ip or not valid_ip(target_ip):
    return jsonify({"error": "Invalid IP address"}), 400
  
  try:
    #safe and restricted nmap scan
    command = ["C:\\Program Files (x86)\\Nmap\\nmap.exe", "-F", target_ip]

    result = subprocess.check_output(command, stderr=subprocess.STDOUT, universal_newlines=True)

    return jsonify({"result": result})
  
  except subprocess.CalledProcessError as e:
    return jsonify({"error": "Scan failed"}), 500
  

  if __name__ == "__main__":
    app.run(debug=True)



