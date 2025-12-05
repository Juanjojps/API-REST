import sys
import asyncio
import qasync
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QScrollArea, QHBoxLayout, QLabel, QPushButton, QMessageBox)
from PySide6.QtCore import QTimer, Qt
from api_service import ServicioCripto
from ui_components import TarjetaCripto

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Monitor Cripto Pro")
        self.resize(400, 700)
        
        # Cargar Estilos
        with open("styles.qss", "r") as f:
            self.setStyleSheet(f.read())
            
        # Servicios
        self.servicio_api = ServicioCripto()
        self.tarjetas = {} # Almacenar referencias de tarjetas por símbolo
        
        # Configuración UI
        self.configurar_interfaz()
        
        # Temporizador de auto-actualización
        self.temporizador = QTimer()
        self.temporizador.timeout.connect(lambda: asyncio.ensure_future(self.refrescar_datos()))
        self.temporizador.start(10000) # 10 segundos
        
        # Carga Inicial
        asyncio.ensure_future(self.refrescar_datos())

    def configurar_interfaz(self):
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        layout_principal = QVBoxLayout(widget_central)
        
        # Cabecera
        layout_cabecera = QHBoxLayout()
        titulo = QLabel("Monitor Cripto")
        titulo.setObjectName("TituloPrincipal")
        
        boton_actualizar = QPushButton("Actualizar")
        boton_actualizar.setObjectName("BotonActualizar")
        boton_actualizar.clicked.connect(lambda: asyncio.ensure_future(self.refrescar_datos()))
        
        layout_cabecera.addWidget(titulo)
        
        # Etiqueta de Modo Demo
        self.etiqueta_demo = QLabel("MODO OFFLINE / DEMO")
        self.etiqueta_demo.setStyleSheet("color: #FF5252; font-weight: bold; border: 1px solid #FF5252; padding: 4px; border-radius: 4px;")
        self.etiqueta_demo.setVisible(False)
        layout_cabecera.addWidget(self.etiqueta_demo)
        
        layout_cabecera.addStretch()
        layout_cabecera.addWidget(boton_actualizar)
        layout_principal.addLayout(layout_cabecera)
        
        # Área de Scroll para Tarjetas
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.contenido_scroll = QWidget()
        self.contenido_scroll.setObjectName("ContenidoScroll")
        self.layout_tarjetas = QVBoxLayout(self.contenido_scroll)
        self.layout_tarjetas.setAlignment(Qt.AlignTop)
        self.layout_tarjetas.setSpacing(10)
        
        scroll.setWidget(self.contenido_scroll)
        layout_principal.addWidget(scroll)

    async def refrescar_datos(self):
        print("Refrescando datos...")
        try:
            datos = await self.servicio_api.obtener_top_criptos(limite=20)
            
            # Actualizar visibilidad de etiqueta Demo
            self.etiqueta_demo.setVisible(self.servicio_api.modo_offline)
            
            if datos:
                self.actualizar_interfaz(datos)
            else:
                print("Fallo al obtener datos (retornó None)")
        except Exception as e:
            print(f"ERROR CRÍTICO en refrescar_datos: {e}")
            import traceback
            traceback.print_exc()

    def actualizar_interfaz(self, datos):
        try:
            simbolos_existentes = set(self.tarjetas.keys())
            nuevos_simbolos = set(item['simbolo'] for item in datos)
            
            # Actualizar o Crear Tarjetas
            for item in datos:
                simbolo = item['simbolo']
                nombre = item['nombre']
                precio = item['precioUsd']
                cambio = item['cambioPorcentual24Hr']
                
                if simbolo in self.tarjetas:
                    self.tarjetas[simbolo].actualizar_datos(precio, cambio)
                else:
                    tarjeta = TarjetaCripto(nombre, simbolo, precio, cambio)
                    self.layout_tarjetas.addWidget(tarjeta)
                    self.tarjetas[simbolo] = tarjeta
                    
            # Eliminar tarjetas antiguas (si las hay)
            for simbolo in simbolos_existentes - nuevos_simbolos:
                tarjeta = self.tarjetas.pop(simbolo)
                self.layout_tarjetas.removeWidget(tarjeta)
                tarjeta.deleteLater()
        except Exception as e:
            print(f"Error actualizando UI: {e}")
            import traceback
            traceback.print_exc()

    def closeEvent(self, event):
        print("Cerrando ventana...")
        asyncio.ensure_future(self.servicio_api.cerrar())
        super().closeEvent(event)

async def main():
    pass

if __name__ == "__main__":
    print("Iniciando aplicación...")
    app = QApplication(sys.argv)
    loop = qasync.QEventLoop(app)
    asyncio.set_event_loop(loop)
    
    ventana = VentanaPrincipal()
    ventana.show()
    print("Ventana mostrada. Entrando en bucle de eventos.")
    
    with loop:
        loop.run_forever()
    print("Bucle de eventos finalizado.")
