from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QHBoxLayout
from PySide6.QtCore import Qt

class TarjetaCripto(QFrame):
    def __init__(self, nombre, simbolo, precio, cambio_24h):
        super().__init__()
        self.setFrameShape(QFrame.StyledPanel)
        self.setFrameShadow(QFrame.Raised)
        self.setObjectName("TarjetaCripto")
        
        self.layout = QVBoxLayout(self)
        
        # Cabecera: Nombre y Símbolo
        self.layout_cabecera = QHBoxLayout()
        self.etiqueta_nombre = QLabel(nombre)
        self.etiqueta_nombre.setObjectName("NombreCripto")
        self.etiqueta_simbolo = QLabel(simbolo)
        self.etiqueta_simbolo.setObjectName("SimboloCripto")
        self.layout_cabecera.addWidget(self.etiqueta_nombre)
        self.layout_cabecera.addStretch()
        self.layout_cabecera.addWidget(self.etiqueta_simbolo)
        
        # Precio
        self.etiqueta_precio = QLabel(f"${float(precio):,.2f}")
        self.etiqueta_precio.setObjectName("PrecioCripto")
        self.etiqueta_precio.setAlignment(Qt.AlignCenter)
        
        # Cambio 24h
        self.etiqueta_cambio = QLabel(f"{float(cambio_24h):.2f}%")
        self.etiqueta_cambio.setObjectName("CambioCripto")
        self.etiqueta_cambio.setAlignment(Qt.AlignRight)
        
        self.layout.addLayout(self.layout_cabecera)
        self.layout.addWidget(self.etiqueta_precio)
        self.layout.addWidget(self.etiqueta_cambio)
        
        self.actualizar_estilo(float(cambio_24h))

    def actualizar_datos(self, precio, cambio_24h):
        self.etiqueta_precio.setText(f"${float(precio):,.2f}")
        self.etiqueta_cambio.setText(f"{float(cambio_24h):.2f}%")
        self.actualizar_estilo(float(cambio_24h))

    def actualizar_estilo(self, cambio):
        if cambio >= 0:
            self.etiqueta_cambio.setStyleSheet("color: #00E676;") # Verde
        else:
            self.etiqueta_cambio.setStyleSheet("color: #FF5252;") # Rojo
