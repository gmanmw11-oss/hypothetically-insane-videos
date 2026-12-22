import ssl, edge_tts.communicate as c
c._SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
exec(open("/home/user/hypothetically-insane-videos/tools/hi-engine2/voice.py").read())
