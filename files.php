<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <title>File caricati</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #f3f4f6;
      display: flex;
      justify-content: center;
      align-items: flex-start;
      height: 100vh;
      margin: 0;
      padding: 2rem;
    }

    .file-list {
      background: white;
      padding: 2rem;
      border-radius: 12px;
      box-shadow: 0 4px 12px rgba(0,0,0,0.1);
      max-width: 600px;
      width: 100%;
    }

    h2 {
      text-align: center;
      margin-bottom: 1.5rem;
    }

    ul {
      list-style: none;
      padding: 0;
    }

    li {
      margin-bottom: 0.8rem;
    }

    a {
      color: #2563eb;
      text-decoration: none;
    }

    a:hover {
      text-decoration: underline;
    }
  </style>
</head>
<body>
  <div class="file-list">
    <h2>File caricati</h2>
    <ul>
      <?php
      $uploadDir = "/var/backups/uploaded/";
      $webPath = "/uploaded/";

      if (is_dir($uploadDir)) {
          $files = scandir($uploadDir);
          foreach ($files as $file) {
              if ($file !== "." && $file !== "..") {
                  echo "<li><a href='" . $webPath . rawurlencode($file) . "' target='_blank'>" . html>              }
          }
      } else {
          echo "<li>Nessun file trovato.</li>";
      }
      ?>
    </ul>
    <a href="index.html">⬅️ Torna al form</a>
  </div>
</body>
</html>
