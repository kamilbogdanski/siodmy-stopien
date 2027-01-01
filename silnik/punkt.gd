@tool
class_name Punkt
extends Marker3D
## Miejsce, które można obejrzeć. Po kliknięciu silnik woła funkcję punkt_<nazwa węzła> z fabula/miejsca/<miejsce>.gd.

@export var podpis := ""             ## tekst przy kropce
@export var stan_przy := Vector3.ZERO  ## gdzie ma stanąć detektyw
@export var przejscie := ""          ## jeśli wpisane, punkt przenosi do tego wnętrza
@export var wyjscie := false         ## wygląda jak przejście, ale o tym, dokąd, decyduje funkcja punkt_<nazwa>
@export var ukryty := false          ## widać go dopiero w świetle latarki
