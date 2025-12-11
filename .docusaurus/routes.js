import React from 'react';
import ComponentCreator from '@docusaurus/ComponentCreator';

export default [
  {
    path: '/ai-humanoid-robotics-book/blog',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog', '01e'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/archive',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/archive', '7de'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/tags',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/tags', '29c'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/tags/docusaurus',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/tags/docusaurus', 'b5c'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/tags/hello',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/tags/hello', '374'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/welcome',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/welcome', '202'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/docs',
    component: ComponentCreator('/ai-humanoid-robotics-book/docs', 'f73'),
    routes: [
      {
        path: '/ai-humanoid-robotics-book/docs/intro',
        component: ComponentCreator('/ai-humanoid-robotics-book/docs/intro', 'c9c'),
        exact: true
      },
      {
        path: '/ai-humanoid-robotics-book/docs/module1/ros2-fundamentals',
        component: ComponentCreator('/ai-humanoid-robotics-book/docs/module1/ros2-fundamentals', '382'),
        exact: true,
        sidebar: "bookSidebar"
      },
      {
        path: '/ai-humanoid-robotics-book/docs/module2/digital-twin-simulation',
        component: ComponentCreator('/ai-humanoid-robotics-book/docs/module2/digital-twin-simulation', '4a1'),
        exact: true,
        sidebar: "bookSidebar"
      },
      {
        path: '/ai-humanoid-robotics-book/docs/module3/isaac-ai-brain',
        component: ComponentCreator('/ai-humanoid-robotics-book/docs/module3/isaac-ai-brain', 'a8a'),
        exact: true,
        sidebar: "bookSidebar"
      },
      {
        path: '/ai-humanoid-robotics-book/docs/module4/vla-capstone',
        component: ComponentCreator('/ai-humanoid-robotics-book/docs/module4/vla-capstone', '1af'),
        exact: true,
        sidebar: "bookSidebar"
      }
    ]
  },
  {
    path: '/ai-humanoid-robotics-book/',
    component: ComponentCreator('/ai-humanoid-robotics-book/', '0cd'),
    exact: true
  },
  {
    path: '*',
    component: ComponentCreator('*'),
  },
];
