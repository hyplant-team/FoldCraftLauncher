/*
 * Hello Minecraft! Launcher
 * Copyright (C) 2020  huangyuhui <huanghongxun2008@126.com> and contributors
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <https://www.gnu.org/licenses/>.
 */
package com.tungsten.fcl.game;

import android.content.Context;
import android.util.Log;

import com.mio.data.Renderer;
import com.mio.device.VulkanCheckManager;
import com.mio.manager.RendererManager;
import com.mio.util.LauncherUtilKt;
import com.tungsten.fcl.R;
import com.tungsten.fcl.setting.VersionSetting;
import com.tungsten.fcl.util.RuntimeUtils;
import com.tungsten.fclauncher.bridge.FCLBridge;
import com.tungsten.fcl.FCLApp;
import com.tungsten.fclcore.auth.AuthInfo;
import com.tungsten.fclcore.game.GameRepository;
import com.tungsten.fclcore.game.LaunchOptions;
import com.tungsten.fclcore.game.Version;
import com.tungsten.fclcore.launch.DefaultLauncher;
import com.tungsten.fclcore.util.Logging;
import com.tungsten.fclcore.util.io.FileUtils;
import com.tungsten.fclcore.util.versioning.GameVersionNumber;
import com.tungsten.fcllibrary.util.LocaleUtils;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Map;
import java.util.logging.Level;

public final class FCLGameLauncher extends DefaultLauncher {

    private final VersionSetting setting;

    public FCLGameLauncher(Context context, GameRepository repository, Version version, AuthInfo authInfo, LaunchOptions options, VersionSetting setting) {
        super(context, repository, version, authInfo, options);
        this.setting = setting;
    }

    @Override
    protected Map<String, String> getConfigurations() {
        Map<String, String> res = super.getConfigurations();
        // res.put("${launcher_name}", "");
        // res.put("${launcher_version}", "");
        return res;
    }

    private void generateOptionsTxt() {
        File optionsFile = new File(repository.getRunDirectory(version.getId()), "options.txt");
        if (optionsFile.exists()) {
            return;
        }
        try {
            RuntimeUtils.copyAssets(context, "options.txt", optionsFile.getAbsolutePath());
        } catch (IOException e) {
            Logging.LOG.log(Level.WARNING, "Unable to generate options.txt", e);
        }
    }

    @Override
    public FCLBridge launch() throws IOException, InterruptedException {
        // FileUtils.deleteDirectoryQuietly(new File(String.valueOf(context.getCacheDir()).replaceAll("cache","code_cache")));
        generateOptionsTxt();
        return super.launch();
    }
}
