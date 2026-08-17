# Copyright 2026 Wong Hoi Sing Edison <hswong3i@pantarei-design.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

%global debug_package %{nil}

%global source_date_epoch_from_changelog 0

Name: python-atlassian-python-api
Epoch: 100
Version: 5.0.2
Release: 1%{?dist}
BuildArch: noarch
Summary: Python Atlassian REST API Wrapper
License: Apache-2.0
URL: https://github.com/atlassian-api/atlassian-python-api/tags
Source0: %{name}_%{version}.orig.tar.gz
BuildRequires: fdupes
BuildRequires: python-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-pip

%description
The atlassian-python-api library provides a simple and convenient way to 
interact with Atlassian products (such as Jira Service management, Jira
Software, Confluence, Bitbucket and apps Insight, X-Ray) using Python.

%prep
%autosetup -T -c -n %{name}_%{version}-%{release}
tar -zx -f %{S:0} --strip-components=1 -C .

%build
pip wheel \
    --no-deps \
    --no-build-isolation \
    --wheel-dir=dist \
    .

%install
pip install \
    --no-deps \
    --ignore-installed \
    --root=%{buildroot} \
    --prefix=%{_prefix} \
    dist/*.whl
find %{buildroot}%{python3_sitelib} -type f -name '*.pyc' -exec rm -rf {} \;
fdupes -qnrps %{buildroot}%{python3_sitelib}

%check

%if 0%{?suse_version} >= 1500
%package -n python%{python3_version_nodots}-atlassian-python-api
Summary: Python Atlassian REST API Wrapper
Requires: python3
Requires: python3-beautifulsoup4
Requires: python3-deprecated
Requires: python3-jmespath
Requires: python3-oauthlib
Requires: python3-requests
Requires: python3-requests-oauthlib
Requires: python3-typing-extensions
Provides: python3-atlassian-python-api = %{epoch}:%{version}-%{release}
Provides: python3dist(atlassian-python-api) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}-atlassian-python-api = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}dist(atlassian-python-api) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}-atlassian-python-api = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}dist(atlassian-python-api) = %{epoch}:%{version}-%{release}

%description -n python%{python3_version_nodots}-atlassian-python-api
The atlassian-python-api library provides a simple and convenient way to 
interact with Atlassian products (such as Jira Service management, Jira
Software, Confluence, Bitbucket and apps Insight, X-Ray) using Python.

%files -n python%{python3_version_nodots}-atlassian-python-api
%license LICENSE
%{python3_sitelib}/*
%endif

%if !(0%{?suse_version} >= 1500)
%package -n python3-atlassian-python-api
Summary: Python Atlassian REST API Wrapper
Requires: python3
Requires: python3-beautifulsoup4
Requires: python3-deprecated
Requires: python3-jmespath
Requires: python3-oauthlib
Requires: python3-requests
Requires: python3-requests-oauthlib
Requires: python3-typing-extensions
Provides: python3-atlassian-python-api = %{epoch}:%{version}-%{release}
Provides: python3dist(atlassian-python-api) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}-atlassian-python-api = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}dist(atlassian-python-api) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}-atlassian-python-api = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}dist(atlassian-python-api) = %{epoch}:%{version}-%{release}

%description -n python3-atlassian-python-api
The atlassian-python-api library provides a simple and convenient way to
interact with Atlassian products (such as Jira Service management, Jira
Software, Confluence, Bitbucket and apps Insight, X-Ray) using Python.

%files -n python3-atlassian-python-api
%license LICENSE
%{python3_sitelib}/*
%endif

%changelog
