import pandas as pd
from src.extract import Extraction
import pytest
import requests

# python -m pytest test/test_extract.py -v

def test_extract_fred(mocker):

    # 1. Simulamos la respuesta de FRED
    respuesta_fred = {
        "observations": [
            {"date": "2026-01-01", "value": "100.5"},
            {"date": "2026-01-02", "value": "101.2"},
            {"date": "2026-01-03", "value": "."}
        ]
    }

    # 2. Mockeamos requests.get
    mock_get = mocker.patch("src.extract.requests.get")

    # 3. Configuramos la respuesta simulada
    mock_get.return_value.json.return_value = respuesta_fred

    # 4. Ejecutamos el método real
    extractor = Extraction()

    resultado = extractor.extract_fred(
        observation_start="2026-01-01",
        observation_end="2026-12-31",
        series_id="DGS10",
        fred_api_key="fake_api_key"
    )

    # 5. Comprobamos los resultados
    assert isinstance(resultado, pd.DataFrame)

    assert resultado["value"].iloc[0] == 100.5
    assert resultado["value"].iloc[1] == 101.2
    assert pd.isna(resultado["value"].iloc[2])

    # 6. Comprobamos que se llamó a requests.get
    mock_get.assert_called_once()


def test_extract_fred_http_error(mocker):

    # Simulamos requests.get
    mock_get = mocker.patch("src.extract.requests.get")

    # Simulamos un error HTTP
    mock_get.return_value.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("404 Not Found")
    )

    extractor = Extraction()

    with pytest.raises(RuntimeError, match="HTTP error occurred"):
        extractor.extract_fred(
            observation_start="2026-01-01",
            observation_end="2026-12-31",
            series_id="DGS10",
            fred_api_key="fake_api_key"
        )