import 'package:flutter/material.dart';

import 'app.dart';
import 'backend/demo_gamevoice_repository.dart';

const _backendUrl = String.fromEnvironment(
  'GAMEVOICE_BACKEND_URL',
  defaultValue: 'http://localhost:8010',
);

const _apiToken = String.fromEnvironment('GAMEVOICE_API_TOKEN');

const _useDemoRepository = bool.fromEnvironment(
  'GAMEVOICE_USE_DEMO_REPOSITORY',
  defaultValue: true,
);

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(
    GameVoiceApp(
      backendUrl: _backendUrl,
      apiToken: _apiToken,
      repository: _useDemoRepository
          ? DemoGameVoiceRepository(baseUri: Uri.parse(_backendUrl))
          : null,
    ),
  );
}
