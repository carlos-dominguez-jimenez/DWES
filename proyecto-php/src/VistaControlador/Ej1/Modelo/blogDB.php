<?php
abstract class BlogDB {
    private static $server = 'localhost';
    private static $db = 'blog';
    private static $user = 'root';
    private static $password = '';

    public static function conexion() {
        try {
            $conexion = new PDO("mysql:host".self::$server.";dbname=".self::$db.";charset=utf8", self::$user, self::$password);
        } catch (PDOException $e) {
            echo "No se ha podido establecer conexión con el servidor.<br>";
            die("ERROR: " . $e->getMessage());
        }
        return $conexion;
    }
}
?>