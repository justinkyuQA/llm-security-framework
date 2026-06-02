from engine.commands.registry import register
from engine.runtime.daemon import start, stop, restart, status


@register("dev", "Start daemon server")
def dev(args):
    start()
    return status()


@register("dev-stop", "Stop daemon server")
def dev_stop(args):
    stop()
    return status()


@register("dev-restart", "Restart daemon server")
def dev_restart(args):
    restart()
    return status()


@register("dev-status", "Check daemon status")
def dev_status(args):
    return status()
