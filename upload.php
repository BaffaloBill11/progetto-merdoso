<?php
$target_dir = "/var/backups/uploaded/";
if (!file_exists($target_dir)) {
    mkdir($target_dir, 0777, true);
}

$target_file = $target_dir . basename($_FILES["fileToUpload"]["name"]);

$uploadSuccess = move_uploaded_file($_FILES["fileToUpload"]["tmp_name"], $target_file);
$filename = htmlspecialchars(basename($_FILES["fileToUpload"]["name"]));
?>
<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>Risultato upload</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #f3f4f6;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 100vh;
      margin: 0;
    }

    .message-box {
      background: white;
      padding: 2rem 3rem;
      border-radius: 12px;
      box-shadow: 0 4px 12px rgba(0,0,0,0.1);
      text-align: center;
      max-width: 400px;
    }

    .success {
      color: #16a34a;
      font-size: 1.2rem;
    }

    .error {
      color: #dc2626;
      font-size: 1.2rem;
    }

    a {
      display: inline-block;
      margin-top: 1rem;
      color: #2563eb;
      text-decoration: none;
      font-weight: bold;
    }

    a:hover {
      text-decoration: underline;
    }
  </style>
</head>
<body>
  <div class="message-box">
    <?php if ($uploadSuccess): ?>
      <p class="success">✅ File caricato correttamente:<br><strong><?= $filename ?></strong></p>
    <?php else: ?>
      <p class="error">❌ Errore nel caricamento del file.</p>
    <?php endif; ?>
    <a href="index.html">⬅️ Torna al modulo</a>
  </div>
</body>
</html>
