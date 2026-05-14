#Sistema de descuentos
nombre = input('Ingrese el nombre del cliente : ')#nombre del cliente
tipo = input(f'Tipo de cliente: normal/premiun/vip : ').lower()#Tipo de cliente
compra = float(input(f'Ingrese el valor de la compra : '))#Total a pagar o el valor de la compra
    
descuento = 0 #descuento inicial
if tipo == ('normal'):
    descuento = 0   #descuento del tipo de cliente: normal


elif tipo == ('premium'):
    descuento = 10  #descuento del tipo de cliente: premium

elif tipo == ('vip'):
    descuento = 20 #descuento del tipo de cliente: vip

if compra > 500000: #descuento adicional por compras de mas de 500.000$
    descuento += 5

valor_descuento = compra * descuento / 100 #cuanto es el valor total del descuento
total_pagar = compra - valor_descuento #total a pagar con el descuento incluido
print(f'Cliente {nombre}')
print(f'Descuento aplicado {descuento} %')
print(f'Total a pagar {total_pagar}')    
