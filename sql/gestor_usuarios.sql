-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 10-12-2026 a las 05:01:04
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `gestor_usuarios`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `correo` varchar(255) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `created_at` datetime NOT NULL DEFAULT current_timestamp(),
  `updated_at` datetime NOT NULL DEFAULT current_timestamp(),
  `deleted_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`id`, `nombre`, `correo`, `password_hash`, `created_at`, `updated_at`, `deleted_at`) VALUES
(1, 'Usuario Prueba', 'prueba@correo.com', '$2b$12$JdQoHAPrpQEDtn5WXq8FJOqZPh1R6dj5vu8Bg.iEbfeJ78fbqQXdK', '2026-12-06 19:29:07', '2026-12-06 19:29:07', NULL),
(2, 'Alexander', 'alexqueimo2003@gmail.com', '$2b$12$jOczAH.q69NWuyfoa45OO.s9K0vjtuajTTaz8hDoznzm0gaWi0bb6', '2026-12-06 22:01:56', '2026-12-06 22:01:56', NULL),
(3, 'Santiago Rojas', 'satiago5000@pron.com', '$2b$12$de7/DYe33W.1/NvTX/XRiefrUcHp4.dqgz.y9xhVmmWn6DXY4NcWS', '2026-12-06 22:53:25', '2026-12-06 22:53:25', NULL),
(4, 'Usuario Demo 1', 'demo1@correo.com', '$2b$12$IQRv7g/omLGoLZ5/jvkaxe8PvLV0T.l9X4a0RxTwkN.zN/jWTqP0y', '2026-12-08 01:10:11', '2026-12-08 01:10:11', NULL),
(5, 'Usuario Demo 2', 'demo2@correo.com', '$2b$12$lavQUUbtqabIvklBq9fIyuPB4Kg8OySCagFa9vNcKuNtHAW3LpcRK', '2026-12-08 01:10:12', '2026-12-08 01:10:12', NULL),
(6, 'Usuario Demo 3', 'demo3@correo.com', '$2b$12$oXA8qEF6cH2mISNfL76S.eb9UAHbjhwqioCRtzQjP9tSHjuSrICky', '2026-12-08 01:10:12', '2026-12-08 01:10:12', NULL),
(7, 'Usuario Demo 4', 'demo4@correo.com', '$2b$12$s5RLfYhBi.dbEi7/8Nrk1OZytCXp7vAvRprQZeuKXeIKgNKuG5PIS', '2026-12-08 01:10:13', '2026-12-08 01:10:13', NULL),
(8, 'Usuario Demo 5', 'demo5@correo.com', '$2b$12$3BYKix5ng.xUXnFVe1679OIf5zCJ/cHnxD3brMJgbk4rEfoqSqOFC', '2026-12-08 01:10:13', '2026-12-08 01:10:13', NULL),
(9, 'Usuario Demo 6', 'demo6@correo.com', '$2b$12$GLbmporGWcmSxXNiau/znuFxg1BxlB4BiKru5aVuenYAEtvW0SEmi', '2026-12-08 01:10:13', '2026-12-08 01:10:13', NULL),
(10, 'Usuario Demo 7', 'demo7@correo.com', '$2b$12$iGonq6e2pQGyJzY.iV/ZTuvJ7.zPXgdzkhbv4Achc8uWl3N8YwxNm', '2026-12-08 01:10:14', '2026-12-08 01:10:14', NULL),
(11, 'Usuario Demo 8', 'demo8@correo.com', '$2b$12$eZ28kgElucWYiSiNLbWGzeJJ8BF05Fxq2VOt0pAVJhGJC8BYqAngS', '2026-12-08 01:10:14', '2026-12-08 01:10:14', NULL),
(12, 'Usuario Demo 9', 'demo9@correo.com', '$2b$12$JsawhBsQBqua8Jqpb5JZceAQRz0r45OvHbLmZT1fqTxYwoOOD27ta', '2026-12-08 01:10:14', '2026-12-08 01:10:14', NULL),
(13, 'Usuario Demo 10', 'demo10@correo.com', '$2b$12$eqCzBdXw2ev46sy8djmWt.ffLEia/DqJD6JfyAFw29/RPehOXTkEu', '2026-12-08 01:10:15', '2026-12-08 01:10:15', NULL),
(14, 'Usuario Demo 11', 'demo11@correo.com', '$2b$12$/qaz92JrMdqOuLLWxxPHH.lHfvwdFEV4A5LW0B9XrCSfp/PFaFeEu', '2026-12-08 01:10:15', '2026-12-08 01:10:15', NULL),
(15, 'Usuario Demo 12', 'demo12@correo.com', '$2b$12$U68fHiM/IDWysGh1Q8ZFZeOIJxRhBjfFATirS8YZTM/iLorpNEmha', '2026-12-08 01:10:15', '2026-12-08 01:10:15', NULL),
(16, 'Usuario Demo 13', 'demo13@correo.com', '$2b$12$YT1e5UogacaPlD1UuT1JqOQDfpp.EAKs4sdKjF8/qWyVOkkKVQsES', '2026-12-08 01:10:16', '2026-12-08 01:10:16', NULL),
(17, 'Usuario Demo 14', 'demo14@correo.com', '$2b$12$YEymx76qWCwcIoavIJMdb.VwA16gEDic4XXOBtwsU0m1SN.2S8Wm6', '2026-12-08 01:10:16', '2026-12-08 01:10:16', NULL),
(18, 'Usuario Demo 15', 'demo15@correo.com', '$2b$12$l3j2UY9grzyODE10YmCU0.MTDaqWKQV54Ufz.EfUlO02aIav4aokq', '2026-12-08 01:10:16', '2026-12-08 01:10:16', NULL),
(19, 'Usuario Demo 16', 'demo16@correo.com', '$2b$12$1/uFguy2IBbRGY.tvuXuu.azu4q36.FX7R4U53FvQIZiWzBRlw2zm', '2026-12-08 01:10:17', '2026-12-08 01:10:17', NULL),
(20, 'Usuario Demo 17', 'demo17@correo.com', '$2b$12$Wq4Tofqg9cmLXCoZR0lzlOBvDN//malISAfv2.3XdZZ3XbMsJhcee', '2026-12-08 01:10:17', '2026-12-08 01:10:17', NULL),
(21, 'Usuario Demo 18', 'demo18@correo.com', '$2b$12$zw2JZpe2iqI2OuLj61ofwOcxD2qUIeJvYIl0K2IwKVFSFehVeU30e', '2026-12-08 01:10:17', '2026-12-08 01:10:17', NULL),
(22, 'Usuario Demo 19', 'demo19@correo.com', '$2b$12$YMxsXN5fkg40onE3qpBWGO7lvfGfo/.I0oiGClti6catGaY0GexIW', '2026-12-08 01:10:18', '2026-12-08 01:10:18', NULL),
(23, 'Usuario Demo 20', 'demo20@correo.com', '$2b$12$uNhkykvgbRUuN0f8lHiOSuDY46DJZhf.juHHmG4jtwsV7as0ScLXG', '2026-12-08 01:10:18', '2026-12-08 01:10:18', NULL),
(24, 'Usuario Demo 21', 'demo21@correo.com', '$2b$12$V9u1s7FjRVaeUZNuMiw7wuFWqa45.JQ2v.2GIY271pOfs276oWFHm', '2026-12-08 01:10:18', '2026-12-08 01:10:18', NULL),
(25, 'Usuario Demo 22', 'demo22@correo.com', '$2b$12$NGtuiBRSDHXmIpgcCazww.uKUpcCYQb3RT6csna3xeYKe76cR0M12', '2026-12-08 01:10:19', '2026-12-08 01:10:19', NULL),
(26, 'Usuario Demo 23', 'demo23@correo.com', '$2b$12$RD5Gp/0Z7mpa/vRMSlygpeKA9nI6hYFFBNTRBcfxzpU/u5pjTRjhK', '2026-12-08 01:10:19', '2026-12-08 01:10:19', NULL),
(27, 'Usuario Demo 24', 'demo24@correo.com', '$2b$12$yE54syo2IlnxqHJ8JWq/PupAO1qYZKyC407hMR2MCdewTFrNuygeC', '2026-12-08 01:10:19', '2026-12-08 01:10:19', NULL),
(28, 'Usuario Demo 25', 'demo25@correo.com', '$2b$12$Fa2.odi7WEVRcdPz3oKRZeCYgIr7zgLLiIBwLgv5I01HZc4641BmO', '2026-12-08 01:10:20', '2026-12-08 01:10:20', NULL),
(29, 'Usuario Demo 26', 'demo26@correo.com', '$2b$12$rCj1nuOR3fxzDjqGT4z3AuWW7U5AJVhTQxFyTfV6aunpDe79nefem', '2026-12-08 01:10:20', '2026-12-08 01:10:20', NULL),
(30, 'Usuario Demo 27', 'demo27@correo.com', '$2b$12$4ZgqEFktV/YIvIVAvmqppuaChZRdv1aRDWA.dRvoUQy4Gk0Jrc2SS', '2026-12-08 01:10:20', '2026-12-08 01:10:20', NULL),
(31, 'Usuario Demo 28', 'demo28@correo.com', '$2b$12$/wrCHs9W0.LcRmHC2S0mK.tcS1dmsDeN1F953grXBnK1VfpdHDKLi', '2026-12-08 01:10:21', '2026-12-08 01:10:21', NULL),
(32, 'Usuario Demo 29', 'demo29@correo.com', '$2b$12$YoKfFXwZS3UvFoDQfCrCbuAfqmBNycyKLjLD4vP2QMxCCTwfA7Xaq', '2026-12-08 01:10:21', '2026-12-08 01:10:21', NULL),
(33, 'Usuario Demo 30', 'demo30@correo.com', '$2b$12$v/TvLXA9T9/t8NGgzfK41.r6q./lqDis/RjLQUSelWGmiuZP6LbB6', '2026-12-08 01:10:21', '2026-12-08 01:10:21', NULL),
(34, 'Usuario Demo 31', 'demo31@correo.com', '$2b$12$60lNm03j/V3Y7.ldSa/O7eeRFR8DCpjBqITcH7mv10P3iBPsNDhxC', '2026-12-08 01:10:22', '2026-12-08 01:10:22', NULL),
(35, 'Usuario Demo 32', 'demo32@correo.com', '$2b$12$YBihiHhiFuv9tjiDdZCzreznM9Y29msJG.VZMKGQ0GfvZpgNgvo7.', '2026-12-08 01:10:22', '2026-12-08 01:10:22', NULL),
(36, 'Usuario Demo 33', 'demo33@correo.com', '$2b$12$zYKopgqZzLy3YenX7fYZjueiZgs1u1746eCksWtMQ0uWuJQ6ERjNq', '2026-12-08 01:10:22', '2026-12-08 01:10:22', NULL),
(37, 'Usuario Demo 34', 'demo34@correo.com', '$2b$12$Wmvok7EKNuZeZ/pNvh/tJe0K095lnNCRMWwyEtaxWfxANOU0rxxN6', '2026-12-08 01:10:23', '2026-12-08 01:10:23', NULL),
(38, 'Usuario Demo 35', 'demo35@correo.com', '$2b$12$Cqe1xx1302j2AvZu8KCV5e36nApckRh7A1duyTR1ZB9mT0Qh6XUIO', '2026-12-08 01:10:23', '2026-12-08 01:10:23', NULL),
(39, 'Usuario Demo 36', 'demo36@correo.com', '$2b$12$Cph4NsgiDz9AKkYSA8FWMuGYDAvZT6k9XYivc9FqiqmyefA0Mrefa', '2026-12-08 01:10:23', '2026-12-08 01:10:23', NULL),
(40, 'Usuario Demo 37', 'demo37@correo.com', '$2b$12$fXDsO24jGoG.ZyUO/Q2APuZMbHepz3Gk54f.3UwcRnZn0Q5qlXpP6', '2026-12-08 01:10:24', '2026-12-08 01:10:24', NULL),
(41, 'Usuario Demo 38', 'demo38@correo.com', '$2b$12$6yxFsJ0BXYWByrqNqJoRquA5HiTPZAXdmfnS8PeJWjbi25VxGTjwe', '2026-12-08 01:10:24', '2026-12-08 01:10:24', NULL),
(42, 'Usuario Demo 39', 'demo39@correo.com', '$2b$12$8CQZFPamqHk2zPnqCNhu8.BrnbbCGjloTr0P44QkRUGhPHhvGde.G', '2026-12-08 01:10:24', '2026-12-08 01:10:24', NULL),
(43, 'Usuario Demo 40', 'demo40@correo.com', '$2b$12$TGAbTgdpdYWJGmn5YaiB.eIgh4cHHKmXmqVwhpUDngehB6Lijhtie', '2026-12-08 01:10:25', '2026-12-08 01:10:25', NULL),
(44, 'Usuario Demo 41', 'demo41@correo.com', '$2b$12$/m4CNVUKbIf38JaydfBIbukVR1kRre9tAHkiCMOc7MhZ/L4x1Kwj.', '2026-12-08 01:10:25', '2026-12-08 01:10:25', NULL),
(45, 'Usuario Demo 42', 'demo42@correo.com', '$2b$12$IUVkTGcQBWAS/Mvn0cMteOjzbdcXAanxZbjPci9iJsgj4AhMG9kPi', '2026-12-08 01:10:25', '2026-12-08 01:10:25', NULL),
(46, 'Usuario Demo 43', 'demo43@correo.com', '$2b$12$tkLbE6Fi2/bf55poOxoqEeqBppQKocC5ReR6CBkcVURkRfq8qiXw.', '2026-12-08 01:10:26', '2026-12-08 01:10:26', NULL),
(47, 'Usuario Demo 44', 'demo44@correo.com', '$2b$12$iY3Tt46YtRmL.73lPPjFyOQIz48pn02KkUIhTpYst3//z8exCD.xG', '2026-12-08 01:10:26', '2026-12-08 01:10:26', NULL),
(48, 'Usuario Demo 45', 'demo45@correo.com', '$2b$12$E9TkeUmKqslOX9EEHfeueOx3mrJMk3oSM0nXT2ond2WBFov2wRROq', '2026-12-08 01:10:26', '2026-12-08 01:10:26', NULL),
(49, 'Usuario Demo 46', 'demo46@correo.com', '$2b$12$4QOZKbrJxKPkRLrxkWyk3u7fbyFC/cbsFRJQmT3NXQUiTeQOoJuYS', '2026-12-08 01:10:27', '2026-12-08 01:10:27', NULL),
(50, 'Usuario Demo 47', 'demo47@correo.com', '$2b$12$25X9ktr0qm5amzpe.6ku7O9oD.ZFzxrBz8f56VnfTLVAX0cBZgDHW', '2026-12-08 01:10:27', '2026-12-08 01:10:27', NULL),
(51, 'Usuario Demo 48', 'demo48@correo.com', '$2b$12$Ecff3BGVHJwIUqdlRlHaLOJcOGAhLKZI5fEm7ezOT.lx3diK9Rzua', '2026-12-08 01:10:27', '2026-12-08 01:10:27', NULL),
(52, 'Usuario Demo 49', 'demo49@correo.com', '$2b$12$GHiIQ1hdvJkUgirhu3WKyeyVdTm0SYx866vRkb/SAT4lviS/5YQIO', '2026-12-08 01:10:27', '2026-12-08 01:10:27', NULL),
(53, 'Usuario Demo 50', 'demo50@correo.com', '$2b$12$Nfi0AqZPGcAjxCo7kCl29.fp1ElHEtRMCnRxgPYw624NcEECnsuuq', '2026-12-08 01:10:28', '2026-12-08 01:10:28', NULL),
(54, 'Alfredo Matias', 'alfredomatias@gmail.com', '$2b$12$NK95ybXH/F.Bo5kA4PPa5uzO6uGgic7EEZLDP8LXQkDWKegsqniOK', '2026-12-09 18:28:58', '2026-12-09 18:28:58', NULL);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=55;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
