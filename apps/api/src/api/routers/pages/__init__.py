"""Free, public pages. Everything here is anonymous and indexable: the point is that search
engines and people reach it without an account, then convert on kommunradar.online."""

from fastapi import params

segment = ""

dependencies: tuple[params.Depends, ...] = ()
