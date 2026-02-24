from extractor import UltraReceiptExtractor

html_content = """
<!DOCTYPE html>
<html>
 <head>
  <title></title>
  <meta http-equiv="Content-Type" content="text/html; charset=utf-8" />
  <meta name="format-detection" content="telephone=no">
  <style type="text/css">
			body {background:white; margin: 0; padding: 0;}
			img {height: auto;}
			u + #body a {color:inherit; cursor:text !important; text-decoration:none; font-size:inherit; font-family:inherit; font-weight:inherit; line-height:inherit;}
			.ExternalClass *{line-height:100%;}
			a {text-decoration: none; color: inherit;}
		
</style>
 </head>
 <body id="body" yahoo bgcolor="#ffffff" leftmargin="0" topmargin="0" marginwidth="0" marginheight="0">
  <table width="600" cellpadding="0" cellspacing="0" border="0" align="center">
   <!-- ::::::::::::::::::::::::::::::::::-->
   <!-- inicio.BODY ::::::::::::::::::::::-->
   <!-- ::::::::::::::::::::::::::::::::::-->
   <!-- inicio.header ::::::::::::::::::::::-->
   <tr>
    <td valign="top" align="center"><img src="https://almacenbcp01.blob.core.windows.net/bcp/NOTIFICACIONES-TD-TC/CompraCanceladaTD/header.png" alt="" width="600"/></td>
   </tr>
   <!-- fin.header ::::::::::::::::::::::-->
   <tr><td height="32px"> </td></tr>
   <!-- inicio.saludo ::::::::::::::::::::::-->
   <tr>
    <td>
     <p style="font-family: Arial, Tahoma, Helvetica; font-size:16px; line-height:24px; text-align:left; margin:0px 24px 0px 24px; color: #1c2e46">Hola <b>Eduardo Farid,</b></p>
     <p style="font-family: Arial, Tahoma, Helvetica; font-size:24px; line-height:32px; text-align:left; margin: 24px 24px 0px 24px; color: #002B93">Realizaste un consumo de <b>S/ 164.16</b> con tu <b>Tarjeta de Débito BCP</b> en <b>Banco Falabella.</b></p>
     <p style="font-family: Arial, Tahoma, Helvetica; font-size:16px; line-height:24px; text-align:left; margin:24px 24px 0px 24px; color: #1c2e46">Por tu seguridad, te enviamos los <b>datos de tu operación.</b></p>
    </td>
   </tr>
   <!-- fin.saludo ::::::::::::::::::::::-->
   <tr><td height="40px"> </td></tr>
   <!-- inicio.tabla_montos ::::::::::::::::::::::-->
   <tr>
    <td>
     <p style="font-family: Arial, Tahoma, Helvetica; font-size:16px; line-height:24px; text-align:left; margin:0px 24px 0px 24px; color: #002A8D"><b>Monto</b></p>
    </td>
   </tr>
   <tr><td height="16px"> </td></tr>
   <tr>
    <td> 
     <table width="552" cellpadding="0" cellspacing="0" border="0" align="center">
      <tr>
       <td style="width:276px; -webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:left; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top" >Total del consumo</td>
       <td style="-webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica;  font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:right; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top"><b>S/ 164.16</b></td>
      </tr>
     </table>
    </td>
   </tr>
   <!-- fin.tabla_montos ::::::::::::::::::::::-->
   <tr><td height="40px"> </td></tr>
   <!-- inicio.tabla_datos ::::::::::::::::::::::--> 
   <tr>
    <td>
     <p style="font-family: Arial, Tahoma, Helvetica; font-size:16px; line-height:24px; text-align:left; margin:0px 24px 0px 24px; color: #002A8D"><b>Datos de la operación</b></p>
    </td>
   </tr>
   <tr><td height="16px"> </td></tr>
   <tr>
    <td>
     <table width="552" cellpadding="0" cellspacing="0" border="0" align="center">
      <tr>
       <td style="width:276px; -webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:left; border-bottom: 1px solid #EAEFF5" bgcolor="#FFFFFF" valign="top">Operación realizada</td>
       <td style="-webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:right; border-bottom: 1px solid #EAEFF5" bgcolor="#FFFFFF" valign="top"><b>Consumo Tarjeta de Débito</b></td>
      </tr>
      <tr>
       <td style="width:276px; -webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:left; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top">Fecha y hora</td>
       <td style="-webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:right; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top"><b><a href="" style="text-decoration:none; white-space:nowrap; color:#202E44 !important; cursor:text !important;">19 de febrero de 2026 - 08:31 AM</a></b></td>
      </tr>
      <tr>
       <td style="width:276px; -webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:left; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top">Número de Tarjeta de Débito</td>
       <td style="-webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:right; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top"><b>************6890</b></td>
      </tr>
      <tr>
       <td style="width:276px; -webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:left; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top">Empresa</td>
       <td style="-webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:right; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top"><b>Banco Falabella</b></td>
      </tr>
      <tr>
       <td style="width:276px; -webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:left; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top">Número de operación</td>
       <td style="-webkit-text-size-adjust:none; font-family: Arial, Tahoma, Helvetica; font-size:14px; line-height:24px; padding: 24px 0px 24px 0px; color:#202E44; text-align:right; border-bottom: 1px solid #EAEFF5" bgcolor="#ffffff" valign="top"><b><a href="" style="text-decoration:none; white-space:nowrap; color:#202E44 !important; cursor:text !important;">755282</a></b></td>
      </tr>
     </table>
    </td>
   </tr>
   <!-- fin.tabla_datos ::::::::::::::::::::::--> 
   <tr><td height="40px"> </td></tr>
   
    <!-- inicio.banner_informativo ::::::::::::::::::::::-->
   <tr>
    <td>
     <table style="background-color:#EBF4FF; border-radius: 0px; margin:0px 24px 0px 24px;" width="552" cellpadding="0" cellspacing="0" border="0" align="center">
      <tr>
       <td valign="top" align="right" width="72">
        <img style="margin:37px 0px 24px 16px; display: block;" src="https://almacenbcp01.blob.core.windows.net/bcp/NOTIFICACIONES-TD-TC/CompraCanceladaTD/icon1.png" alt="" width="72"/>
       </td>
       <td valign="center" align="center" width="16"><strong> </strong></td>
       <td width="360" valign="center">
        <p style="font-family: Arial, Tahoma, Helvetica; font-size:16px; line-height:24px; color:#0A47F0; text-align:left; margin:32px 0px 16px 0px;"><b>¿No reconoces esta operación?</b></p>
        <p style="font-family: Arial, Tahoma, Helvetica; font-size:16px; line-height:24px; color:#1c2e46; text-align:left; margin:0px 24px 0px 0px;">Comunícate inmediatamente con nosotros al</p>
        <p style="font-family: Arial, Tahoma, Helvetica; font-size:16px; line-height:24px; color:#1c2e46; text-align:left; margin:0px 24px 32px 0px;"><span style="white-space:nowrap; text-decoration:none; color:#1c2e46">(01) </span> <span style="white-space:nowrap; text-decoration:none; color:#1c2e46">311-</span><span style="white-space:nowrap; text-decoration:none; color:#1c2e46">9898</span> anexo *911 para ayudarte a verificarla.</p>
       </td>
      </tr>
     </table>
    </td>
   </tr>
   <!-- fin.banner_informativo ::::::::::::::::::::::-->
   <tr><td height="40px"> </td></tr>
   <!-- inicio.mensaje_cierre ::::::::::::::::::::::--> 
   <tr>
    <td>
     <p style="font-family: Arial, Tahoma, Helvetica; font-size:16px; line-height:32px; text-align:left; margin: 0px 24px 0px 24px; color: #002B93"><b>¡Seguimos mejorando para ti!</b></p>
    </td>
   </tr>
   <!-- fin.mensaje_cierre ::::::::::::::::::::::--> 
   <tr><td height="40px"> </td></tr>
   <!-- inicio.bannerBMO ::::::::::::::::::::::-->
   <tr>
    <td valign="center" align="center" width="600">
     <img src="https://almacenbcp01.blob.core.windows.net/bcp/NOTIFICACIONES-TD-TC/IdTemplate/ccm1_pos_001_001/banner-ofertas-bmo-para-ti-v25.png" alt="" width="600" style="display:block;"/>
    </td>
   </tr>
   <!-- fin.bannerBMO ::::::::::::::::::::::-->
   
   <!-- inicio.footer ::::::::::::::::::::::-->
   <tr>
    <td valign="center" align="center" width="600">
     <img src="https://almacenbcp01.blob.core.windows.net/bcp/NOTIFICACIONES-TD-TC/IdTemplate/ccm1_pos_001_001/cierre.png" alt="" width="600" style="display:block;"/>
    </td>
   </tr>
   <!-- fin.footer ::::::::::::::::::::::-->
   <tr><td height="24px"> </td></tr>
   <!-- inicio.legal ::::::::::::::::::::::-->  
   <tr>
    <td>
     <table align="center" width="552" cellpadding="0" cellspacing="0" border="0">
      <tr>
       <td>
        <table align="center" width="552" cellpadding="0" cellspacing="0" border="0">
        <tr>
         <td valign="top" align="center" width="78">
          <img style="margin:0px 0px 0px 0px; display: block;" src="https://almacenbcp01.blob.core.windows.net/bcp/NOTIFICACIONES-TD-TC/CompraCanceladaTD/sello-compromiso.png" alt="" width="78"/>
         </td>
         <td valign="center" align="center" width="24"> 
         </td>
         <td width="450" valign="top" style="font-family: Arial, Tahoma, Helvetica;  font-size:9px; line-height:16px; color:#002a8d; text-align:justify;">
          <p style="font-family: Arial, Tahoma, Helvetica; font-size:9px; line-height:16px; text-align:justify; margin:0px 0px 0px 0px;"><b>Juntos somos más seguros</b></p>
          <p style="font-family: Arial, Tahoma, Helvetica; font-size:9px; line-height:16px; text-align:justify; margin:0px 0px 0px 0px;">El BCP nunca te solicitará datos confidenciales por correo, tales como tu clave secreta de cajero de 4 dígitos, clave de internet de 6 dígitos, número de tu tarjeta de débito o crédito, fecha de vencimiento, código CVV, código de validación OTP o clave Token, para resolver supuestos problemas con tus cuentas o para participar en sorteos o promociones.</p>
         </td>
        </tr>
        </table>
       </td>
                    </tr>
        <tr><td height="16px"> </td></tr>
      <tr>
       <td width="552" valign="top" style="font-family: Arial, Tahoma, Helvetica;  font-size:9px; line-height:16px; color:#002a8d; text-align:justify;">
                <p style="font-family: Arial, Tahoma, Helvetica; font-size: 9px; line-height: 16px; text-align: justify; margin: 0px 0px 0px 0px;">Nuestros correos personalizados con botón o link, únicamente te dirigirán a <span style="white-space:nowrap; text-decoration:none; color:#002a8d">www.viabcp.com</span> o sus páginas internas, es decir, que contengan <span style="white-space:nowrap; text-decoration:none; color:#002a8d">.viabcp.com</span> en la dirección web. En caso tengas dudas sobre alguna comunicación del BCP puedes comunicarte con nosotros a través de nuestras redes sociales, al grupo de Facebook Alerta Fraude o llamando al <span style="white-space:nowrap; text-decoration:none; color:#002a8d">(01) </span> <span style="white-space:nowrap; text-decoration:none; color:#002a8d">311-</span><span style="white-space:nowrap; text-decoration:none; color:#002a8d">9898.</span></p>
      <p style="font-family: Arial, Tahoma, Helvetica; font-size: 9px; line-height: 16px; text-align: justify; margin: 0px 0px 0px 0px;">Nuestros e-mails no incluirán archivos adjuntos (a excepción del envío de los estados de cuenta u otros documentos solicitados y/o coordinados previamente con nosotros).</p>
      <p style=" font-family: Arial, Tahoma, Helvetica; font-size: 9px; line-height: 16px; text-align: justify; margin: 0px 0px 0px 0px;">Para conocer más sobre las principales modalidades de fraude, aprender a reconocerlas y cómo protegerte, ingresa a <span style="white-space:nowrap; text-decoration:none; color:#002a8d">https://www.viabcp.com/seguridad</span> y mantente atento a las publicaciones periódicas que realizamos en nuestras redes sociales.</p>
       </td>
      </tr>
                 </table>
             </td>
          </tr>
          <tr><td height="16px"> </td></tr>
          <tr>
    <td>
     <table align="center" width="552" cellpadding="0" cellspacing="0" border="0">
      <tr>
       <td>
        <table width="552" cellpadding="0" cellspacing="0" border="0" align="center">
         <tr>
          <td width="470" valign="top" style="font-family: Arial, Tahoma, Helvetica;  font-size:9px; line-height:16px; color:#1c2e46; text-align:justify;">
                      <p style="font-family: Arial, Tahoma, Helvetica; font-size:9px; line-height:16px; text-align:justify; margin:0px 0px 0px 0px;">Si deseas desafiliarte del Servicio de Notificaciones BCP, puedes realizarlo respondiendo al correo <span style="white-space:nowrap; text-decoration:none; color:#1c2e46;"><b>notificacionescrm@bcp.com.pe</b></span> con el asunto <b>“REMOVER”</b>. Tu solicitud será atendida en un plazo de 72 horas. Ten en cuenta que al elegir esta opción dejarás de recibir información importante sobre el control y seguridad de tus Tarjetas BCP. En caso desees volver a recibir estas notificaciones deberás escribir al mismo buzón <span style="white-space:nowrap; text-decoration:none; color:#1c2e46;"><b>notificacionescrm@bcp.com.pe</b></span>  con el asunto <b>“RECIBIR”</b>. Si este correo omite vocales, tildes, letras “ñ” o éstas son cambiadas por otros caracteres, no se debe a errores ortográficos del Banco de Crédito BCP. El sistema de correo electrónico del BCP está destinado únicamente para fines de negocio, cualquier otro uso contraviene las políticas del Banco. Toda la información del negocio contenida en este mensaje es confidencial y de uso exclusivo del BCP. Su divulgación, copia y/o adulteración están prohibidas y solo debe ser conocida por la persona a quien se dirige este mensaje. Esta información se envía de acuerdo a la legislación correo electrónico comercial no solicitado - SPAM según Leyes 28493 y 29246. Banco de Crédito del Perú S.A. - RUC: <span style="white-space:nowrap; text-decoration:none; color:#1c2e46;">20100047218</span>.</p>
          </td>
         </tr>
        </table>
       </td>
      </tr>
     </table>
    </td>
          </tr>
   <!-- fin.legal ::::::::::::::::::::::-->  
          <tr><td height="32px"> </td></tr>
       </table>
    <img src="https://u26359554.ct.sendgrid.net/wf/open?upn=u001.ikvmkWp-2FMq9ZkZonEAHmi-2Bh1bGpiDpZ5bLrDGg4839V77-2FvXsCWQtAxLdOlB04-2FiDrhXfP-2FiqQSNFJBcqBXhLANksx7DjhRTjbwbHjzaFQR13M-2F-2FErNKQepvNzfK6-2Fw7rnQXqQsmO20JviNYj3kPrP8i2-2Bm6qsyoqgoTfxhG-2BHlRybLeIBJTlPvUVNZ7P9ACkCauH6gjcv-2Fc6QaPPfFUjwZ69vZJunnA2xTrCjwGmsQ-3D" alt="" width="1" height="1" border="0" style="height:1px !important;width:1px !important;border-width:0 !important;margin-top:0 !important;margin-bottom:0 !important;margin-right:0 !important;margin-left:0 !important;padding-top:0 !important;padding-bottom:0 !important;padding-right:0 !important;padding-left:0 !important;"/></body>
</html>
"""

from extractor import UltraReceiptExtractor, adapt_to_transaction_schema
import json

extractor = UltraReceiptExtractor()
result = extractor.analyze(html_content)
print("--- Raw Analysis ---")
print(json.dumps(result, indent=2, ensure_ascii=False))

formatted = adapt_to_transaction_schema(result)
print("\n--- Formatted for Transaction ---")
print(json.dumps(formatted, indent=2, ensure_ascii=False))
