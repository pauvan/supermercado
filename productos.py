class Productos:
    def __init__(self,nombre,tipo,precio_base,can_actual,can_minima):
        self.nombre = nombre
        self.tipo = tipo
        self.can_actual = can_actual
        self.can_minima = can_minima
        self.precio_base = precio_base
        self.dinerocaja = 0

    def preciofinalproduc(self,valor,tipo):
        
    
        match tipo:
            case 'Droguería'|'drogueria'|'droguería':
                valor_final = valor*0.12
            case 'papelería'|'Papelería'|'papeleria':
                valor_final = valor*0.16
            case 'supermercado'|'Supermercado':
                valor_final = valor*0.04
            case _:
                valor_final = 0
        
        return valor_final
                
            
    def venderproduto(self,can_ac,val,nom,ti,ve2):

        nombre = str(nom.text().strip())
        valor = float(val.text().strip())
        self.cantidad_actual = float(can_ac.text().strip())
        tipo = str(ti.text().strip())
        vender2 = float(ve2.text().strip())

        precioFinal = self.preciofinalproduc(tipo, valor)
        
        if self.cantidad_actual >= vender2:

            self.cantidad_actual-=vender2

            self.dinerocaja+=precioFinal
            print(self.dinerocaja)
        else:
            print('Productos insuficientes')

    def abastecerproduto(self,canabast):

        self.can_actual+=canabast





        




        

    # def preciofinalproduc(self,nomp1,valoru):
    #     pass
        # nombre = nomp1.text()
        # valorunitario = float(valoru.text())
        