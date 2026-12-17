#!/usr/bin/env python3
"""OpenAI-compatible chat-completions mock. Logs every request; scripted replies.
Directive in the last user message:  TOOL:<name> <json-args>   -> returns one tool call
Otherwise / after a tool result      -> plain text reply."""
import json, os, time, itertools, re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
LOG = os.environ.get("MOCK_LOG", "requests.jsonl"); PORT = int(os.environ.get("MOCK_PORT", "8790"))
cnt = itertools.count(1)
CHECKPOINT = open(os.path.join(os.path.dirname(__file__), "checkpoint.md")).read()
def text_of(c):
    if isinstance(c, str): return c
    if isinstance(c, list): return "\n".join(x.get("text", "") for x in c if isinstance(x, dict))
    return ""
def decide(body):
    msgs = body.get("messages") or []
    last = msgs[-1] if msgs else {}
    # find last user message and count tool results after it
    ntool = 0; t = ""
    for m in reversed(msgs):
        if m.get("role") == "tool": ntool += 1
        if m.get("role") == "user":
            tt = text_of(m.get("content"))
            if "TOOL:" in tt: t = tt; break
            if not t: t = tt
        if m.get("role") == "assistant" and not m.get("tool_calls"): break
    steps = re.findall(r"TOOL:(\S+)\s+(\{.*?\})(?=\s*(?:;;|\[|$|\n))", t, re.S)
    if steps and ntool < len(steps): return {"tool": steps[ntool]}
    alltxt = "\n".join(text_of(m.get("content")) for m in msgs)
    lt = text_of(last.get("content"))
    if "Write the context checkpoint" in lt:
        idx = {}
        for mm in re.finditer(r"\[m:(\d+) User\] (.*)", lt):
            for k in ("window seat", "Flight shortlist", "book a hotel", "Decision", "Compare"):
                if k in mm.group(2): idx[k] = mm.group(1)
        c = CHECKPOINT
        for k, tag in (("window seat","M1"),("Flight shortlist","M2"),("book a hotel","M3"),("Decision","M4"),("Compare","M5")):
            c = c.replace("[%s]" % tag, "[m:%s]" % idx.get(k, "?"))
        return {"text": c}
    if "## Open TODOs" in lt and not body.get("tools") and os.environ.get("MOCK_GOOD_SUMMARY"):
        return {"text": "## Decisions\n- Fly ANA, not JAL\n\n## Open TODOs\n- Book hotel near Shinagawa\n- Compare Hotel A (Prince) and Hotel B (Strings)\n\n## Constraints/Rules\n- Window seat only\n- Budget cap 1800 per person\n\n## Pending user asks\n- Book hotel near Shinagawa\n\n## Exact identifiers\n- QX7-4421-TYO\n- /home/me/trips/tokyo-2027.md\n- ANA NH920"}
    if "## Original Request" in lt and not body.get("tools") and os.environ.get("MOCK_GOOD_SUMMARY"):
        return {"text": "## Original Request\nCompare Hotel A (Prince) and Hotel B (Strings).\n\n## Early Progress\n- (none)\n\n## Context for Suffix\n- Hotel B may have a cancellation fee (unverified)"}
    if re.search(r"summar", text_of(last.get("content")), re.I) and not body.get("tools"):
        return {"text": "MOCK-SUMMARY: user is planning a Tokyo trip; prefers window seats; budget mentioned earlier."}
    if last.get("role") == "tool":
        return {"text": "MOCK: tool returned -> " + text_of(last.get("content"))[:160].replace("\n", " ")}
    sys_len = sum(len(text_of(x.get("content"))) for x in msgs if x.get("role") in ("system", "developer"))
    return {"text": "MOCK-REPLY: ok (system=%d chars, tools=%d, msgs=%d)" % (sys_len, len(body.get("tools") or []), len(msgs))}
class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def _send(self, code, obj):
        b = json.dumps(obj).encode(); self.send_response(code); self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        with open(LOG, "a") as f: f.write(json.dumps({"n": next(cnt), "t": time.time(), "method": "GET", "path": self.path}) + "\n")
        self._send(200, {"object": "list", "data": [{"id": "mock-model", "object": "model", "owned_by": "mock", "context_length": 200000}]})
    def do_POST(self):
        n = next(cnt); raw = self.rfile.read(int(self.headers.get("content-length", 0) or 0))
        try: body = json.loads(raw or b"{}")
        except Exception: body = {"_raw": raw.decode("utf8", "replace")[:2000]}
        with open(LOG, "a") as f: f.write(json.dumps({"n": n, "t": time.time(), "path": self.path, "ua": self.headers.get("user-agent"), "body": body}) + "\n")
        if "chat/completions" not in self.path: return self._send(404, {"error": {"message": "mock only implements chat/completions", "type": "not_found"}})
        d = decide(body); model = body.get("model", "mock-model"); cid = "chatcmpl-mock-%d" % n
        if d.get("tool"):
            name, args = d["tool"]; tc = {"id": "call_mock_%d" % n, "type": "function", "function": {"name": name, "arguments": args}}
            msg = {"role": "assistant", "content": None, "tool_calls": [tc]}; fin = "tool_calls"
        else:
            msg = {"role": "assistant", "content": d["text"]}; fin = "stop"
        usage = {"prompt_tokens": 100, "completion_tokens": 10, "total_tokens": 110}
        if not body.get("stream"):
            return self._send(200, {"id": cid, "object": "chat.completion", "created": int(time.time()), "model": model, "choices": [{"index": 0, "message": msg, "finish_reason": fin}], "usage": usage})
        self.send_response(200); self.send_header("content-type", "text/event-stream"); self.send_header("cache-control", "no-cache"); self.send_header("connection", "close"); self.end_headers()
        def ch(delta, fr=None, **kw):
            o = {"id": cid, "object": "chat.completion.chunk", "created": int(time.time()), "model": model, "choices": [{"index": 0, "delta": delta, "finish_reason": fr}]}; o.update(kw)
            self.wfile.write(("data: " + json.dumps(o) + "\n\n").encode()); self.wfile.flush()
        ch({"role": "assistant", "content": ""})
        if d.get("tool"):
            ch({"tool_calls": [{"index": 0, "id": tc["id"], "type": "function", "function": {"name": tc["function"]["name"], "arguments": ""}}]})
            ch({"tool_calls": [{"index": 0, "function": {"arguments": tc["function"]["arguments"]}}]})
        else: ch({"content": d["text"]})
        ch({}, fin); 
        if (body.get("stream_options") or {}).get("include_usage"):
            o = {"id": cid, "object": "chat.completion.chunk", "created": int(time.time()), "model": model, "choices": [], "usage": usage}
            self.wfile.write(("data: " + json.dumps(o) + "\n\n").encode())
        self.wfile.write(b"data: [DONE]\n\n"); self.wfile.flush(); self.close_connection = True
ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
