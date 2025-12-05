import aiohttp
import asyncio
import logging

class ServicioCripto:
    URL_BASE = "https://api.coingecko.com/api/v3"

    def __init__(self):
        self.sesion = None
        self.modo_offline = False
        self._error_registrado = False

    async def obtener_sesion(self):
        if self.sesion is None:
            self.sesion = aiohttp.ClientSession()
        return self.sesion

    async def obtener_top_criptos(self, limite=10):
        """
        Obtiene las 'limite' criptomonedas principales.
        """
        url = f"{self.URL_BASE}/coins/markets"
        params = {
            'vs_currency': 'usd',
            'order': 'market_cap_desc',
            'per_page': limite,
            'page': 1,
            'sparkline': 'false'
        }
        
        try:
            sesion = await self.obtener_sesion()
            async with sesion.get(url, params=params) as respuesta:
                if respuesta.status == 200:
                    datos = await respuesta.json()
                    self.modo_offline = False
                    
                    # Transformar datos de CoinGecko al formato esperado
                    datos_formateados = []
                    for item in datos:
                        datos_formateados.append({
                            "nombre": item.get("name"),
                            "simbolo": item.get("symbol", "").upper(),
                            "precioUsd": item.get("current_price"),
                            "cambioPorcentual24Hr": item.get("price_change_percentage_24h")
                        })
                    
                    return datos_formateados
                else:
                    logging.error(f"Error obteniendo datos: {respuesta.status}")
                    return None
        except Exception as e:
            self.modo_offline = True
            if not self._error_registrado:
                print(f"Red no disponible ({e}). Cambiando a Modo Offline/Demo.")
                self._error_registrado = True
            return self.obtener_datos_prueba()

    def obtener_datos_prueba(self):
        return [
            {"nombre": "Bitcoin", "simbolo": "BTC", "precioUsd": "95000.00", "cambioPorcentual24Hr": "2.5"},
            {"nombre": "Ethereum", "simbolo": "ETH", "precioUsd": "4800.00", "cambioPorcentual24Hr": "-1.2"},
            {"nombre": "Solana", "simbolo": "SOL", "precioUsd": "145.00", "cambioPorcentual24Hr": "5.7"},
            {"nombre": "Cardano", "simbolo": "ADA", "precioUsd": "1.20", "cambioPorcentual24Hr": "0.5"},
            {"nombre": "Ripple", "simbolo": "XRP", "precioUsd": "0.60", "cambioPorcentual24Hr": "-0.8"},
            {"nombre": "Polkadot", "simbolo": "DOT", "precioUsd": "7.50", "cambioPorcentual24Hr": "1.1"},
            {"nombre": "Dogecoin", "simbolo": "DOGE", "precioUsd": "0.15", "cambioPorcentual24Hr": "10.0"},
            {"nombre": "Avalanche", "simbolo": "AVAX", "precioUsd": "35.00", "cambioPorcentual24Hr": "-2.3"}
        ]

    async def cerrar(self):
        if self.sesion:
            await self.sesion.close()
            self.sesion = None
