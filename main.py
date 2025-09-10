# FRANCISCO PINTA LÓPEZ
# PAULA VANESSA LEÓN


from PySide6.QtWidgets import QApplication,QWidget, QPushButton,QAbstractButton, QLabel,QLineEdit

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap,QMovie
import sys,os
from productos import *
from tienda import *


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        # tienda = Tienda()
        
        basedir = os.path.dirname(__file__)
        self.setWindowTitle('Tienda ACME')
        super1 = QLabel(self)
        super1.setPixmap(QPixmap(os.path.join(basedir, "imagenes",'supermarket.png')).scaled(180, 80))
        # imagenes
        caja1 = QLabel(self)
        caja1.setPixmap(QPixmap(os.path.join(basedir, "imagenes",'caja_producto.png')).scaled(115, 90))
        caja1.move(30,145)
        
        # gif
        # label_gif = QLabel(self)
        # label_gif.setScaledContents(True)
        # label_gif.resize(90, 90)
        # label_gif.move(290, 20)
        # self.movie  = QMovie(os.path.join(basedir, 'imagenes', 'shooping.gif' ))
        # self.movie.start()
        # label_gif.setMovie(self.movie)
        
        # Producto 1
        
        super1.move(95,5)
        producto1 = QLabel('Producto 1:',self)
        producto1.move(10,85)
        
        # nombre
        
        nomp1 = QLineEdit(self)
        nomp1.setPlaceholderText('Nombre del producto 1')
        nomp1.setGeometry(85,80,180,25)
        
        # boton actualizar
        actualizar = QPushButton('Actualizar',self)
        actualizar.setGeometry(275,80,136,25)
        # actualizar.clicked.connect(lambda:tienda.preciofinalproducto(nomp1,valoru))
        
        
        # tipo
        
        tipo = QLabel('Tipo:',self)
        tipo.move(165,118)
        
        tipoinput = QLineEdit(self)
        tipoinput.setPlaceholderText('Tipo de producto 1')
        tipoinput.setGeometry(275,112,136,22)
        
        # cantidadbodega
        cantidad = QLabel('Cantidad bodega:',self)
        cantidad.move(165,143)
        
        caninput = QLineEdit(self)
        caninput.setPlaceholderText('Existecias producto 1')
        caninput.setGeometry(275,141,136,22)
        
        # valorU
        valoru = QLabel('Valor unitario:', self)
        valoru.move(165,173)
        
        valoruinput = QLineEdit(self)
        valoruinput.setPlaceholderText('Valor unitario producto 1')
        valoruinput.setGeometry(275,170,136,22)
        
        
        # cantiidad minima
        canmin = QLabel('Cantidad mínima:',self)
        canmin.move(165,201)
        
        camininput = QLineEdit(self)
        camininput.setPlaceholderText('Mínimo de producto 1')
        camininput.setGeometry(275,198,136,22)
        
        # imagenproducto
        
        ima = QLabel('Imagen producto: ',self)
        ima.move(165,228)
        
        imainput = QLineEdit(self)
        imainput.setPlaceholderText('Nombre imagen prod 1')
        imainput.setGeometry(275,225,136,22)

        # boton vender
        vender1 = QPushButton('Vender',self)
        vender1.setGeometry(10,250,70,25)
        
        vender2 = QLineEdit('0',self)
        vender2.setGeometry(90,250,50,25)
        
        # vender1.clicked.connect()
        
        # abastecer
        abastecer1 = QPushButton('Abastecer', self)
        abastecer1.setGeometry(163,250,85,25)
        abastecer2 = QLineEdit('0',self)
        abastecer2.setGeometry(260,250,85,25)
        
        # modificar
        mod1 = QPushButton('Modificar',self)
        mod1.setGeometry(352,250,60,25)
        
        producto1 = Productos(nomp1,tipoinput,valoruinput,caninput,camininput)
        abastecer1.clicked.connect(lambda: producto1.abastecerproduto(caninput,camininput,nomp1))
        

        vender1.clicked.connect(lambda:producto1.venderproduto(caninput,valoruinput,nomp1,tipoinput,vender2))

        
        # -----------------------------------
        # producto 2
        
        super2 = QLabel(self)
        super2.setPixmap(QPixmap(os.path.join(basedir, "imagenes",'supermarket.png')).scaled(170, 80))
        super2.move(525,5)
        
        # nombre
        produc2 = QLabel('Producto 2:',self)
        produc2.move(433,85)
        
        nomp1 = QLineEdit(self)
        nomp1.setPlaceholderText('Nombre del producto 2')
        nomp1.setGeometry(500,80,180,25)
        
        # boton actualizar
        actualizar2 = QPushButton('Actualizar',self)
        actualizar2.setGeometry(685,80,136,25)
        
        caja2 = QLabel(self)
        caja2.setPixmap(QPixmap(os.path.join(basedir, "imagenes",'caja_producto.png')).scaled(115, 90))
        caja2.move(433,145)
        
        # tipo
        
        tipo2 = QLabel('Tipo:',self)
        tipo2.move(570,118)
        
        tipoinput2 = QLineEdit(self)
        tipoinput2.setPlaceholderText('Tipo de producto 2')
        tipoinput2.setGeometry(685,112,136,22)
        
        # cantidadbodega
        cantidad2 = QLabel('Cantidad bodega:',self)
        cantidad2.move(570,143)
        
        caninput2 = QLineEdit(self)
        caninput2.setPlaceholderText('Existecias producto 2')
        caninput2.setGeometry(685,141,136,22)
        
        # valorU
        valoru2 = QLabel('Valor unitario:', self)
        valoru2.move(570,173)
        
        valoruinput2 = QLineEdit(self)
        valoruinput2.setPlaceholderText('Valor unitario producto 2')
        valoruinput2.setGeometry(685,170,136,22)
        
        # cantiidad minima
        canmin2 = QLabel('Cantidad mínima:',self)
        canmin2.move(570,201)
        
        camininput2 = QLineEdit(self)
        camininput2.setPlaceholderText('Mínimo de producto 2')
        camininput2.setGeometry(685,198,136,22)
        
        # imagenproducto
        
        ima2 = QLabel('Imagen producto: ',self)
        ima2.move(570,228)
        
        imainput2 = QLineEdit(self)
        imainput2.setPlaceholderText('Nombre imagen prod 2')
        imainput2.setGeometry(685,225,136,22)

        # boton vender
        vender3 = QPushButton('Vender',self)
        vender3.setGeometry(433,250,70,25)
        
        vender4 = QLineEdit('0',self)
        vender4.setGeometry(513,250,50,25)
        
        # abastecer
        abastecer3 = QPushButton('Abastecer', self)
        abastecer3.setGeometry(570,250,85,25)
        abastecer4 = QLineEdit('0',self)
        abastecer4.setGeometry(660,250,85,25)
        
        # modificar
        mod2 = QPushButton('Modificar',self)
        mod2.setGeometry(761,250,60,25)
        
    #--------------------------------------------------------
    # Producto 3
    
        producto3 = QLabel('Producto 3:',self)
        producto3.move(10,292)
        
        # nombre
        
        nomp3 = QLineEdit(self)
        nomp3.setPlaceholderText('Nombre del producto 3')
        nomp3.setGeometry(85,287,180,25)
        
        # boton actualizar
        actualizar3 = QPushButton('Actualizar',self)
        actualizar3.setGeometry(275,287,136,25)
        
        caja3 = QLabel(self)
        caja3.setPixmap(QPixmap(os.path.join(basedir, "imagenes",'caja_producto.png')).scaled(115, 90))
        caja3.move(30,350)
        
        # tipo
        
        tipo3 = QLabel('Tipo:',self)
        tipo3.move(165,350)
        
        tipoinput3 = QLineEdit(self)
        tipoinput3.setPlaceholderText('Tipo de producto 3')
        tipoinput3.setGeometry(275,325,136,22)
        
        # cantidadbodega
        cantidad3 = QLabel('Cantidad bodega:',self)
        cantidad3.move(165,325)
        
        caninput3 = QLineEdit(self)
        caninput3.setPlaceholderText('Existecias producto 3')
        caninput3.setGeometry(275,355,136,22)
        
        # valorU
        valoru3 = QLabel('Valor unitario:', self)
        valoru3.move(165,385)
        
        valoruinput3 = QLineEdit(self)
        valoruinput3.setPlaceholderText('Valor unitario producto 3')
        valoruinput3.setGeometry(275,385,136,22)
        
        # cantiidad minima
        canmin3 = QLabel('Cantidad mínima:',self)
        canmin3.move(165,416)
        
        camininput3 = QLineEdit(self)
        camininput3.setPlaceholderText('Mínimo de producto 3')
        camininput3.setGeometry(275,416,136,22)
        
        # imagenproducto
        
        ima3 = QLabel('Imagen producto: ',self)
        ima3.move(165,450)
        
        imainput3 = QLineEdit(self)
        imainput3.setPlaceholderText('Nombre imagen prod 3')
        imainput3.setGeometry(275,450,136,22)

        # boton vender
        vender5 = QPushButton('Vender',self)
        vender5.setGeometry(10,475,70,25)
        
        vender6 = QLineEdit('0',self)
        vender6.setGeometry(90,475,50,25)
        
        # abastecer
        abastecer5 = QPushButton('Abastecer', self)
        abastecer5.setGeometry(163,475,85,25)
        abastecer6 = QLineEdit('0',self)
        abastecer6.setGeometry(260,475,85,25)
        
        # modificar
        mod3 = QPushButton('Modificar',self)
        mod3.setGeometry(352,475,60,25)
        
    # -------------------------------------------------------
    # Producto 4
        
        # nombre
        produc4 = QLabel('Producto 4:',self)
        produc4.move(433,292)
        
        nomp4 = QLineEdit(self)
        nomp4.setPlaceholderText('Nombre del producto 4')
        nomp4.setGeometry(500,287,180,25)
        
        # boton actualizar
        actualizar4 = QPushButton('Actualizar',self)
        actualizar4.setGeometry(685,287,136,25)
        
        caja4 = QLabel(self)
        caja4.setPixmap(QPixmap(os.path.join(basedir, "imagenes",'caja_producto.png')).scaled(115, 90))
        caja4.move(433,350)
        
        # tipo
        
        tipo4 = QLabel('Tipo:',self)
        tipo4.move(570,325)
        
        tipoinput4 = QLineEdit(self)
        tipoinput4.setPlaceholderText('Tipo de producto 4')
        tipoinput4.setGeometry(685,325,136,22)
        
        # cantidadbodega
        cantidad4 = QLabel('Cantidad bodega:',self)
        cantidad4.move(570,355)
        
        caninput4 = QLineEdit(self)
        caninput4.setPlaceholderText('Existecias producto 4')
        caninput4.setGeometry(685,355,136,22)
        
        # valorU
        valoru4 = QLabel('Valor unitario:', self)
        valoru4.move(570,385)
        
        valoruinput4 = QLineEdit(self)
        valoruinput4.setPlaceholderText('Valor unitario producto 4')
        valoruinput4.setGeometry(685,385,136,22)
        
        # cantiidad minima
        canmin4 = QLabel('Cantidad mínima:',self)
        canmin4.move(570,416)
        
        camininput4 = QLineEdit(self)
        camininput4.setPlaceholderText('Mínimo de producto 4')
        camininput4.setGeometry(685,416,136,22)
        
        # imagenproducto
        
        ima4 = QLabel('Imagen producto: ',self)
        ima4.move(570,450)
        
        imainput4 = QLineEdit(self)
        imainput4.setPlaceholderText('Nombre imagen prod 4')
        imainput4.setGeometry(685,448,136,22)

        # boton vender
        vender7 = QPushButton('Vender',self)
        vender7.setGeometry(433,475,70,25)
        
        vender8 = QLineEdit('0',self)
        vender8.setGeometry(513,475,50,25)
        
        # abastecer
        abastecer7 = QPushButton('Abastecer', self)
        abastecer7.setGeometry(570,475,85,25)
        abastecer8 = QLineEdit('0',self)
        abastecer8.setGeometry(660,475,85,25)
        
        # modificar
        mod2 = QPushButton('Modificar',self)
        mod2.setGeometry(761,475,60,25)
    
        estadi = QLabel('Estadísticas',self)
        # estadi.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        estadi.move(365,500)
        font = estadi.font()
        font.setPointSize(15)
        estadi.setFont(font)
        
        # produc mas vendido
        promas = QPushButton('Producto(s) más vendido(s)',self)
        promas.setGeometry(12,530,155,25)
        inputpomas = QLineEdit(self)
        font = inputpomas.font()
        font.setPointSize(7)
        inputpomas.setFont(font)
        inputpomas.setPlaceholderText('mostrará uno o más productos separados por;  ')
        inputpomas.setGeometry(170,530,230,25)
        
        # dinero caja
        dincaja = QLabel('Dinero en caja:', self)
        dincaja.move(12,570)
        
        inputdin = QLineEdit(self)
        inputdin.setPlaceholderText('$ 0')
        inputdin.setGeometry(170,565,260,25)
        
        # promenos
        
        promenos = QPushButton('Producto(s) menos vendido(s)',self)
        promenos.setGeometry(440,530,168,25)
        
        inputpromenos = QLineEdit(self)
        inputpromenos.setPlaceholderText('mostrará uno o más productos separados por;  ')
        inputpromenos.setGeometry(610,530,210,25)
        font = inputpromenos.font()
        font.setPointSize(7)
        inputpromenos.setFont(font)
        
        proven = QLabel("Promedio de ventas: ", self)
        proven.move(443,570)
        
        inputproven = QLineEdit(self)
        inputproven.setPlaceholderText("$ 0")
        inputproven.setGeometry(610,565,210,25)
        
    
    
        
        
        
        
if __name__=="__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    window.resize(832,610)
    app.exec()