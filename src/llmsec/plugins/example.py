from llmsec.plugins import register_plugin

@register_plugin
def echo_plugin(payload):
    return {"echo": payload}
