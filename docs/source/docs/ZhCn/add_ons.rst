创意工坊、内容包与插件
----------------------

可以加入别人做的东西：场景、预设、宠物家园的家具与主题，以及插件。

Steam 创意工坊
==============

需要 Steam 版的 FrontEngine，而且 Steam 要开着。

1. 在 *预设* 菜单选 *管理创意工坊* ，再按 *连接 Steam* 。
2. 在 Steam 订阅的内容会列在 *订阅内容* 。选一项，按 *载入／导入所选内容* 。
3. 到它所属的页面启动。家具与主题在下次启动 FrontEngine 后就会出现在宠物家园。

如果你改过下载的内容，而新版本来了，FrontEngine 会问你要留哪一个。

想分享自己的作品，在同一个窗口填写 *发布／更新* ：文件、1 MB 以下的预览图、标题。一开始是不公开的，可以先在 Steam 上看看。

分享的内容只能有图片、视频、声音、模型与设置。含有程序或网页文件的项目，FrontEngine 会拒收；网址可以用。
发布时会去掉指向你电脑里文件的路径。

没有 Steam 的话， *导入创意工坊内容* 可以读取你已经有的文件夹。

家具包
======

在 :doc:`pet_home` 的 *设置* 标签页按 *打开家具包文件夹* ，把家具包的文件夹放进去，下次启动后商店里就有。
家具包有问题时，同一个标签页会说明原因。移除家具包后，它的家具会留在存档里，等它回来。

家具包只有图片与说明，不可能执行任何东西。 `如何制作家具包（英文） <https://github.com/JeffreyChen-SteamProjects/FrontEngine/blob/main/docs/formats/home-pack-v1.md>`_ 。

插件
====

插件是程序，FrontEngine 能做的它都能做，所以只使用你信任的人写的插件。

1. 把它放进设置旁边的 ``plugins`` 文件夹。
2. 开启 *载入外挂(进阶)* ，重新启动 FrontEngine。
3. FrontEngine 会显示插件说它需要什么，并问你要不要载入。插件的程序一改变就会再问一次。

*撤销插件授权* 会收回所有权限。 `如何写插件（英文） <https://github.com/JeffreyChen-SteamProjects/FrontEngine/blob/main/docs/development.md#plugins>`_ 。
