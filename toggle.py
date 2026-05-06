import ctypes
import asyncio
import json
import random
import winreg
import os

def configurar_estilo():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Control Panel\Desktop', 0, winreg.KEY_SET_VALUE) as key:
            winreg.SetValueEx(key, 'WallpaperStyle', 0, winreg.REG_SZ, '10')  # Preencher
            winreg.SetValueEx(key, 'TileWallpaper', 0, winreg.REG_SZ, '0')   # Não repetir
        print("Estilo do papel de parede configurado para 'Preencher'.")
    except Exception as e:
        print(f"Erro ao configurar o estilo do papel de parede: {e}.")
        
async def escolher_papel():
    base_path = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_path, 'papeis.json')
    
    with open(json_path, 'r') as f:
        papeis = json.load(f)
    papel = random.choice(papeis)    
    nome = papel['nome']
    path = papel['path']    
    
    return path, nome

async def set_wallpaper(path, nome):
    try:
        
        path = os.path.normpath(os.path.abspath(path))
        
        configurar_estilo()
        
        await asyncio.sleep(300)
        
        ctypes.windll.user32.SystemParametersInfoW(20, 0, path, 3)
        print(f"Wallpaper alterado com sucesso para {nome}!")
    except Exception as e:
        print(f"Erro ao alterar o wallpaper: {e}.")
        
async def main():
    path, nome = await escolher_papel()
    await set_wallpaper(path, nome)

if __name__ == "__main__":
    asyncio.run(main())