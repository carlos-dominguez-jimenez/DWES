function eliminar(tipo) {
    var x = confirm("¿Estás seguro de que deseas eliminar este " + tipo + "?");
    if (x)
        return true;
    else
        return false;
}
