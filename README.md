<div align="center">
    <h1>McImage</h1>
    <p>RCON Minecraft script in Python, building images in world with blocks</p>
    <a href="https://github.com/CodCatDev/McImage/stargazers">
    <img alt="Stargazers" src="https://img.shields.io/github/stars/CodCatDev/McImage?style=for-the-badge&logo=github&color=f4dbd6&logoColor=f4dbd6&labelColor=302D41"></a>
    <a href="https://github.com/CodCatDev/McImage/releases/latest">
    <img alt="Releases" src="https://img.shields.io/github/release/CodCatDev/McImage.svg?style=for-the-badge&logo=semantic-release&color=f5bde6&logoColor=f5bde6&labelColor=302D41"/></a>
    <a href="https://github.com/CodCatDev/McImage/blob/main/LICENSE">
    <img alt="License" src="https://img.shields.io/github/license/CodCatDev/McImage.svg?style=for-the-badge&logo=creative-commons&color=cba6f7&logoColor=cba6f7&labelColor=302D41"/></a>
    <a href="https://python.org/">
    <img alt="Python" src="https://img.shields.io/badge/PYTHON-3.11+-89b4fa.svg?style=for-the-badge&logo=python&color=89dceb&logoColor=89dceb&labelColor=302D41"/></a>
</div>

## What is McImage?
McImage is a lightweight Python CLI tool that converts images into [Minecraft](https://www.minecraft.net/en-us) pixel art and builds them directly in your world via RCON.

## Key Features
- Direct [RCON](https://minecraft.wiki/w/RCON) Placement: Connects straight to your Minecraft server and constructs the artwork block-by-block, no schematic mods or external plugins required.
- Image Processing: Automatically handles resizing and maps image pixels to matching Minecraft blocks using Pillow.
- Cross-Platform CLI: Runs directly from the terminal on Linux, Windows, and macOS as a standalone command or Python package.
- Support only 1:1 images (in future maybe support all formats of images)

## Quick Start

1. Enable [RCON](https://minecraft.wiki/w/RCON) in your server's `server.properties` (`enable-rcon=true` and set `rcon.password`).
2. Install via pipx or grab a pre-built binary from the Releases 
```bash
pipx install git+https://github.com/CodCatDev/McImage.git
```
3. Run the tool from your terminal
```bash
mcimage -v
```

## Usage

Run the interactive CLI from your terminal:
```bash
mcimage -h
```

Follow the prompts to specify:
1. **RCON Connection:** Server IP/host, RCON port (default `25575`), and password.
2. **Image Path:** Local path to the image file (`.png`, `.jpg`, `.webp`, etc.).
3. **Target Coordinates:** Starting `X Y Z` coordinates in your Minecraft 

## Tips & Troubleshooting

* **Spawn Protection:** Make sure your target coordinates are outside the server's spawn protection radius, or grant operator (`op`) permissions so RCON commands aren't blocked.
* **Chunk Loading:** RCON `/setblock` commands only work in loaded chunks. Keep a player near the build area or force-load the chunks using `/forceload add`.
* **Large Images:** Very high-resolution images will generate thousands of commands. Resize large pictures beforehand or keep dimensions reasonable to avoid server lag.

## Support development

If you find **McImage** useful and want to support future updates, you can buy me a coffee or leave a tip:

[![Boosty](https://img.shields.io/badge/SUPPORT-BOOSTY-fab387.svg?style=for-the-badge&logo=boosty&color=fab387&logoColor=fab387&labelColor=302D41
)](https://boosty.to/codcatdev)
[![DonationAlerts](https://img.shields.io/badge/DONATE-DALINK-f9e2af.svg?style=for-the-badge&logo=buymeacoffee&color=f9e2af&logoColor=f9e2af&labelColor=302D41
)](https://dalink.to/codcatdev)

* **TON/GRAM (TON-NET):** `UQDXCSHWFiftLlU4FkmD58dObB_JKa1IK9pdIlxGedW3xDQG`

Even giving the repository a **Star** helps a lot!

## Thanks

- **[Pillow](https://python-pillow.org)** - for fast image processing and pixel manipulation.
- **[mcrcon](https://github.com/uncaught-exceptions/mcrcon)** - for clean and reliable Minecraft RCON protocol communication.
- All **[Contributors](https://github.com/CodCatDev/McImage/graphs/contributors)** for help!

<p align="center">
    <a href="https://github.com/CodCatDev/McImage/graphs/contributors">
        <img src="https://contrib.rocks/image?repo=CodCatDev/McImage" />
    </a>
</p>

## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.