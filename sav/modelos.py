# modelos.py
# Capa 1 / Entidades: Sistema de Alquiler de Vehículos


class CategoriaVehiculo:
    def __init__(self, nombre_categoria, descripcion=None):
        self.nombre_categoria = nombre_categoria.strip()
        self.descripcion = descripcion.strip() if descripcion and descripcion.strip() else None

    def to_dict(self):
        data = {"nombre_categoria": self.nombre_categoria}
        if self.descripcion is not None:
            data["descripcion"] = self.descripcion
        return data


class Vehiculo:
    def __init__(self, id_categoria, placa, marca, modelo, anio, tarifa_diaria, estado="disponible"):
        self.id_categoria = int(id_categoria)
        self.placa = placa.strip().upper()
        self.marca = marca.strip()
        self.modelo = modelo.strip()
        self.anio = int(anio)
        self.tarifa_diaria = round(float(tarifa_diaria), 2)
        self.estado = estado.strip().lower()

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
        self.id_vehiculo = int(id_vehiculo)
        self.descripcion = descripcion.strip()
        self.costo = round(float(costo), 2)
        self.fecha = fecha.isoformat() if hasattr(fecha, "isoformat") else str(fecha).strip()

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
        self.telefono = telefono.strip() if telefono and telefono.strip() else None
        self.correo = correo.strip() if correo and correo.strip() else None

    def to_dict(self):
        data = {
            "nombres": self.nombres,
            "apellidos": self.apellidos,
            "dni": self.dni,
            "numero_licencia": self.numero_licencia,
        }
        if self.telefono is not None:
            data["telefono"] = self.telefono
        if self.correo is not None:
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
        self.id_cliente = int(id_cliente)
        self.id_vehiculo = int(id_vehiculo)
        self.fecha_inicio = fecha_inicio.isoformat() if hasattr(fecha_inicio, "isoformat") else str(fecha_inicio).strip()
        self.fecha_fin = fecha_fin.isoformat() if hasattr(fecha_fin, "isoformat") else str(fecha_fin).strip()
        self.tarifa_diaria = round(float(tarifa_diaria), 2)
        self.deposito_garantia = round(float(deposito_garantia), 2)
        self.penalidad = round(float(penalidad), 2)
        self.estado = estado.strip().lower()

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
        self.id_alquiler = int(id_alquiler)
        self.monto = round(float(monto), 2)
        self.tipo_pago = tipo_pago.strip().lower()
        self.metodo_pago = metodo_pago.strip().lower()

    def to_dict(self):
        return {
            "id_alquiler": self.id_alquiler,
            "monto": self.monto,
            "tipo_pago": self.tipo_pago,
            "metodo_pago": self.metodo_pago,
        }
