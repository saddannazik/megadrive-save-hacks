#!/usr/bin/env python3
"""
Aplicador de IPS - escolhe o arquivo .ips e a ROM e gera uma ROM nova com o patch.

Uso com janela:   python aplicador_ips.py
Uso por terminal: python aplicador_ips.py patch.ips rom.bin

A ROM original NUNCA é alterada: o resultado é salvo ao lado dela com
" (patched)" no nome.
"""

import hashlib
import os
import sys
import zlib


# ----------------------------------------------------------------------------
# Núcleo: aplicar o IPS
# ----------------------------------------------------------------------------
class IPSError(Exception):
    pass


def apply_ips(rom: bytes, ips: bytes) -> bytes:
    """Aplica um patch IPS em 'rom' e devolve a ROM nova."""
    if ips[:5] != b"PATCH":
        raise IPSError("Este arquivo não parece ser um IPS (falta o cabeçalho PATCH).")

    out = bytearray(rom)
    i = 5
    n = len(ips)
    while True:
        if i + 3 > n:
            raise IPSError("IPS cortado: não encontrei o marcador EOF.")
        if ips[i:i + 3] == b"EOF":
            i += 3
            break
        if i + 5 > n:
            raise IPSError("IPS corrompido: registro incompleto.")
        offset = int.from_bytes(ips[i:i + 3], "big")
        size = int.from_bytes(ips[i + 3:i + 5], "big")
        i += 5
        if size == 0:  # registro RLE: repete um byte
            if i + 3 > n:
                raise IPSError("IPS corrompido: registro RLE incompleto.")
            run = int.from_bytes(ips[i:i + 2], "big")
            data = ips[i + 2:i + 3] * run
            i += 3
        else:
            if i + size > n:
                raise IPSError("IPS corrompido: dados do registro incompletos.")
            data = ips[i:i + size]
            i += size
        end = offset + len(data)
        if end > len(out):  # patch que aumenta a ROM
            out.extend(b"\x00" * (end - len(out)))
        out[offset:end] = data

    # Extensão opcional do IPS: 3 bytes depois do EOF = tamanho final (truncar)
    if n - i == 3:
        final_size = int.from_bytes(ips[i:i + 3], "big")
        if final_size < len(out):
            del out[final_size:]
    return bytes(out)


# ----------------------------------------------------------------------------
# Informações úteis sobre o resultado
# ----------------------------------------------------------------------------
def header_checksum_info(rom: bytes) -> str:
    """Confere o checksum do cabeçalho de uma ROM de Mega Drive."""
    if len(rom) < 0x200 or b"SEGA" not in rom[0x100:0x110]:
        return "Cabeçalho Mega Drive não encontrado (checksum não verificado)."
    stored = int.from_bytes(rom[0x18E:0x190], "big")
    calc = 0
    body = rom[0x200:]
    if len(body) % 2:
        body += b"\x00"
    for k in range(0, len(body), 2):
        calc = (calc + int.from_bytes(body[k:k + 2], "big")) & 0xFFFF
    status = "OK" if stored == calc else "NÃO CONFERE"
    return f"Checksum do cabeçalho: {stored:04X} (calculado {calc:04X}) - {status}"


def describe(rom: bytes) -> str:
    return (
        f"Tamanho: {len(rom)} bytes\n"
        f"CRC32: {zlib.crc32(rom) & 0xFFFFFFFF:08X}\n"
        f"SHA-1: {hashlib.sha1(rom).hexdigest()}\n"
        f"{header_checksum_info(rom)}"
    )


def output_path_for(rom_path: str) -> str:
    """Nome do arquivo novo, sem sobrescrever nada."""
    folder, name = os.path.split(rom_path)
    stem, ext = os.path.splitext(name)
    candidate = os.path.join(folder, f"{stem} (patched){ext}")
    count = 2
    while os.path.exists(candidate):
        candidate = os.path.join(folder, f"{stem} (patched {count}){ext}")
        count += 1
    return candidate


def patch_files(ips_path: str, rom_path: str):
    """Lê os arquivos, aplica e salva. Devolve (caminho_saida, texto_info)."""
    with open(ips_path, "rb") as f:
        ips = f.read()
    with open(rom_path, "rb") as f:
        rom = f.read()
    result = apply_ips(rom, ips)
    out_path = output_path_for(rom_path)
    with open(out_path, "wb") as f:
        f.write(result)
    return out_path, describe(result)


# ----------------------------------------------------------------------------
# Janela simples
# ----------------------------------------------------------------------------
def run_gui():
    import tkinter as tk
    from tkinter import filedialog, messagebox

    root = tk.Tk()
    root.title("Aplicador de IPS")
    root.resizable(False, False)

    ips_var = tk.StringVar()
    rom_var = tk.StringVar()

    def choose_ips():
        path = filedialog.askopenfilename(
            title="Escolha o arquivo IPS",
            filetypes=[("Patch IPS", "*.ips"), ("Todos os arquivos", "*.*")],
        )
        if path:
            ips_var.set(path)

    def choose_rom():
        path = filedialog.askopenfilename(
            title="Escolha a ROM",
            filetypes=[
                ("ROM Mega Drive", "*.bin *.md *.gen *.smd"),
                ("Todos os arquivos", "*.*"),
            ],
        )
        if path:
            rom_var.set(path)

    def apply_clicked():
        if not ips_var.get() or not rom_var.get():
            messagebox.showwarning("Faltou algo", "Escolha o IPS e a ROM primeiro.")
            return
        try:
            out_path, info = patch_files(ips_var.get(), rom_var.get())
        except (IPSError, OSError) as e:
            messagebox.showerror("Erro", str(e))
            return
        status.set("Pronto! Arquivo criado.")
        messagebox.showinfo(
            "Patch aplicado",
            f"Arquivo criado:\n{out_path}\n\n{info}",
        )

    pad = {"padx": 8, "pady": 6}
    tk.Label(root, text="Patch IPS:").grid(row=0, column=0, sticky="e", **pad)
    tk.Entry(root, textvariable=ips_var, width=55).grid(row=0, column=1, **pad)
    tk.Button(root, text="Escolher...", command=choose_ips).grid(row=0, column=2, **pad)

    tk.Label(root, text="ROM:").grid(row=1, column=0, sticky="e", **pad)
    tk.Entry(root, textvariable=rom_var, width=55).grid(row=1, column=1, **pad)
    tk.Button(root, text="Escolher...", command=choose_rom).grid(row=1, column=2, **pad)

    tk.Button(
        root, text="Aplicar patch", command=apply_clicked, width=20, height=2
    ).grid(row=2, column=0, columnspan=3, pady=10)

    status = tk.StringVar(value="A ROM original não é alterada.")
    tk.Label(root, textvariable=status, fg="gray30").grid(
        row=3, column=0, columnspan=3, pady=(0, 8)
    )

    root.mainloop()


# ----------------------------------------------------------------------------
def main():
    if len(sys.argv) == 3:  # modo terminal
        try:
            out_path, info = patch_files(sys.argv[1], sys.argv[2])
        except (IPSError, OSError) as e:
            print("Erro:", e)
            sys.exit(1)
        print("Arquivo criado:", out_path)
        print(info)
    else:
        run_gui()


if __name__ == "__main__":
    main()
