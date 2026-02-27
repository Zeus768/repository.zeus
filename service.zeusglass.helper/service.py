import xbmc
import xbmcaddon

ADDON = xbmcaddon.Addon()

class ZeusGlassService:
    def __init__(self):
        self.monitor = xbmc.Monitor()
        xbmc.log('[Zeus Glass] Service started', xbmc.LOGINFO)
    
    def run(self):
        while not self.monitor.abortRequested():
            if self.monitor.waitForAbort(60):
                break
        xbmc.log('[Zeus Glass] Service stopped', xbmc.LOGINFO)

if __name__ == '__main__':
    service = ZeusGlassService()
    service.run()
