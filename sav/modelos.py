# modelos.py
# Capa 1 / Entidades: Sistema de Alquiler de Vehículos


class CategoriaVehiculo:
    def __init__(self, nombre_categoria, descripcion=None):
        self.nombre_categoria = nombre_categoria
        self.descripcion = descripcion

    def to_dict(self):
        data = {"nombre_categoria": self.nombre_categoria}
        if self.descripcion:
            data["descripcion"] = self.descripcion
        return data


class Vehiculo:
    def __init__(self, id_categoria, placa, marca, modelo, anio, tarifa_diaria, estado="disponible"):
        self.id_categoria = id_categoria
        self.placa = placa.strip().upper()
        self.marca = marca.strip()
        self.modelo = modelo.strip()
        self.anio = int(anio)
        self.tarifa_diaria = float(tarifa_diaria)
        self.estado = estado

    def to_dict(self):
        return {
            "id_categoria": self.id_categoria,
            "placa": self.placa,
            "marca": self.marca,
            "modelo": self.modelo,
            "anio": self.anio,
            "tarifa_diaria": self.tarifa_diaria,
            "estado": self.estado,
        }


class Mantenimiento:
    def __init__(self, id_vehiculo, descripcion, costo, fecha):
        self.id_vehiculo = id_vehiculo
        self.descripcion = descripcion.strip()
        self.costo = float(costo)
        self.fecha = fecha.isoformat() if hasattr(fecha, "isoformat") else str(fecha)

    def to_dict(self):
        return {
            "id_vehiculo": self.id_vehiculo,
            "descripcion": self.descripcion,
            "costo": self.costo,
            "fecha": self.fecha,
        }


class Cliente:
    def __init__(self, nombres, apellidos, dni, numero_licencia, telefono=None, correo=None):
        self.nombres = nombres.strip()
        self.apellidos = apellidos.strip()
        self.dni = dni.strip()
        self.numero_licencia = numero_licencia.strip().upper()
        self.telefono = telefono.strip() if telefono else None
        self.correo = correo.strip() if correo else None

    def to_dict(self):
        data = {
            "nombres": self.nombres,
            "apellidos": self.apellidos,
            "dni": self.dni,
            "numero_licencia": self.numero_licencia,
        }
        if self.telefono:
            data["telefono"] = self.telefono
        if self.correo:
            data["correo"] = self.correo
        return data


class Alquiler:
    def __init__(
        self,
        id_cliente,
        id_vehiculo,
        fecha_inicio,
        fecha_fin,
        tarifa_diaria,
        deposito_garantia=0.0,
        penalidad=0.0,
        estado="reservado",
    ):
        self.id_cliente = id_cliente
        self.id_vehiculo = id_vehiculo
        self.fecha_inicio = fecha_inicio.isoformat() if hasattr(fecha_inicio, "isoformat") else str(fecha_inicio)
        self.fecha_fin = fecha_fin.isoformat() if hasattr(fecha_fin, "isoformat") else str(fecha_fin)
        self.tarifa_diaria = float(tarifa_diaria)
        self.deposito_garantia = float(deposito_garantia)
        self.penalidad = float(penalidad)
        self.estado = estado

    def to_dict(self):
        return {
            "id_cliente": self.id_cliente,
            "id_vehiculo": self.id_vehiculo,
            "fecha_inicio": self.fecha_inicio,
            "fecha_fin": self.fecha_fin,
            "tarifa_diaria": self.tarifa_diaria,
            "deposito_garantia": self.deposito_garantia,
            "penalidad": self.penalidad,
            "estado": self.estado,
        }


class Pago:
    def __init__(self, id_alquiler, monto, tipo_pago, metodo_pago):
        self.id_alquiler = id_alquiler
        self.monto = float(monto)
        self.tipo_pago = tipo_pago
        self.metodo_pago = metodo_pago

    def to_dict(self):
        return {
            "id_alquiler": self.id_alquiler,
            "monto": self.monto,
            "tipo_pago": self.tipo_pago,
            "metodo_pago": self.metodo_pago,
        }