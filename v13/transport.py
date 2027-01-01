"""Inference only. One stateless call."""
import http.client
import json
import socket


class Local(http.client.HTTPConnection):
    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX,socket.SOCK_STREAM)
        self.sock.settimeout(120)
        self.sock.connect(self.host)


def infer(address,prompt):
    request=dict(prompt="<|im_start|>user\n"+prompt+"<|im_end|>\n<|im_start|>assistant\n",
                 n_predict=1,temperature=0,seed=42,cache_prompt=False,grammar="root ::= [ABC]")
    conn=Local(address)
    try:
        conn.request("POST","/completion",json.dumps(request),{"Content-Type":"application/json","Host":"localhost"})
        response=conn.getresponse()
        if response.status!=200:
            raise RuntimeError(response.status)
        reply=json.load(response)
    finally:
        conn.close()
    timings=reply["timings"]
    if timings["cache_n"] or reply["content"] not in list("ABC") or timings["predicted_n"]!=1:
        raise ValueError("invalid reset or response")
    return reply["content"],timings

