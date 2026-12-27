"""Presentation Layer (halaman web)."""

from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from backend.presentation.audit_routes import tracker
from backend.presentation.routes import service

router = APIRouter()
templates = Jinja2Templates(
    directory=Path(__file__).resolve().parents[1] / "templates")


def halaman(request, nama, **data):
    return templates.TemplateResponse(request, nama, data)


@router.get("/")
def dashboard(request: Request):
    return halaman(request, "dashboard.html", r=service.laporan())


@router.get("/kendaraan")
def kendaraan(request: Request):
    return halaman(request, "kendaraan.html")


@router.get("/penyewaan")
def penyewaan(request: Request):
    return halaman(request, "penyewaan.html")


@router.get("/riwayat")
def riwayat(request: Request):
    return halaman(request, "riwayat.html", r=tracker.get_summary())


@router.get("/laporan")
def laporan(request: Request):
    return halaman(request, "laporan.html",
                   r=service.laporan(), sewa=service.daftar_sewa())


@router.get("/csr")
def csr(request: Request):
    return halaman(request, "csr.html")


@router.get("/ssr")
def ssr(request: Request):
    return halaman(request, "ssr.html", kendaraan=service.daftar_kendaraan())
