%global tl_name xmeaning
%global tl_revision 77128

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.0
Release:	%{tl_revision}.1
Summary:	Enhanced implementation of the \meaning primitive
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/xmeaning
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xmeaning.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xmeaning.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xmeaning.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This experimental package extends TeX's \meaning primitive by delivering
clearer, token-specific output linked to the given argument. A starred
variant is also implemented to reveal the meaning of internal macros,
making it easier to retrieve the true replacement text of xparse-defined
macros and other complex macro structures.

