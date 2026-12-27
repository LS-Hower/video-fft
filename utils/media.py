"""第三方配图文件名。场景只引用这里的键，不写路径。许可见 assets/CREDITS.md。"""

# APP_WALL 第二列（英文/缩写）→ raster_images 文件名
APP_RASTER = {
    "audio": "ch00_audio.jpg",
    "imaging": "ch00_imaging.png",
    "OFDM": "ch00_ofdm.jpg",
    "MRI": "ch00_mri.jpg",
    "radar": "ch00_radar.jpg",
    "speech": "ch00_speech.png",
    "spectrum": "ch00_spectrum.png",
    "music": "ch00_music.jpg",
    "seismic": "ch00_seismic.png",
    "astronomy": "ch00_astronomy.jpg",
    "bigint": "ch00_bigint.png",
    "GNSS": "ch00_gnss.jpg",
}

# HumanStory 时间线节点。raster 走 ImageMobject；mark 是大问号。
STORY_MEDIA = {
    "高斯": {
        "kind": "raster",
        "file": "portrait_Gauss.jpg",
        "fit": "cover",
        "light": False,
    },
    "Cooley–Tukey": {
        "kind": "raster",
        "file": "portrait_Tukey.jpg",
        "fit": "cover",
        "light": False,
    },
    "FFTW": {
        "kind": "raster",
        "file": "fftw_logo.png",
        "fit": "contain",
        "light": True,
    },
}
