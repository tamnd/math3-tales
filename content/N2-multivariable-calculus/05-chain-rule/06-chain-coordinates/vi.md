---
title: Vòng quanh, ra xa, lên cao
form: 2
quote: "Quay cho đến khi thấy con bò, rồi đi thẳng hai trăm mét. Nếu con bò đã đi chỗ khác, xin chờ bò về."
by: "Lời chỉ đường trong sổ lưu niệm của căn nhà gỗ"
---

Có ba tin báo về cái mũ của Oliver, và mỗi tin chỉ một chỗ khác nhau.

Lần cuối Oliver thấy cái mũ là trên bãi cỏ quanh ga trên. Căn nhà gỗ báo có một cái mũ cách ga 100 mét về phía tây và 173 mét về phía bắc. Bác giữ cáp ngồi trong ga thì ghi: cách đây 200 mét, tính từ hướng đông quay sang trái một phần ba vòng. Ông láng giềng nuôi dê cũng thấy một cái, cũng cách ga 200 mét, nhưng phải quay sang phải hai phần ba vòng. Oliver rút ra một kết luận rất có lý. Cậu gói ba bữa trưa cho ba chuyến đi, và mừng vì có lắm mũ như vậy.

Vì sao cậu lại ăn cả ba bữa trưa ở cùng một chỗ?

![Hình 1. Ba tin báo và ba bữa trưa.](figs/01-vi.svg)

## Một chỗ, nhiều tên

Hôm nay ga trên là điểm $(0;\ 0)$, và mỗi đơn vị là 100 mét. Căn nhà gỗ gọi tên một chỗ bằng hai quãng đường, $x$ về phía đông và $y$ về phía bắc. Tin của nhà gỗ chỉ điểm $(-1;\ \sqrt3)$, vì $\sqrt3$ khoảng $1{,}73$.

Bác giữ cáp ngồi ở giữa và nhìn được khắp xung quanh. Bác gọi tên một chỗ bằng khoảng cách $r$ và góc quay từ hướng đông sang trái. Sách vở ghi góc quay bằng chữ Hy Lạp $\theta$, đọc là tê-ta. Bác đo góc bằng quãng đường mà góc ấy vạch ra trên đường tròn bán kính 1. Một đơn vị của cách đo này gọi là một **radian**. Như vậy cả vòng là $2\pi$, khoảng $6{,}28$, và một phần ba vòng là $\frac{2\pi}{3}$. Quay sang phải thì góc âm. Hai số này là **tọa độ cực** của điểm, và muốn quay về bản đồ thì tính

$$x=r\cos\theta,\qquad y=r\sin\theta.$$

| Tin của ai | Nói theo cách riêng | Trên bản đồ |
|---|---|---|
| căn nhà gỗ | 1 về phía tây, $\sqrt3$ về phía bắc | $(-1;\ \sqrt3)$ |
| bác giữ cáp | $r=2$ và $\theta=\frac{2\pi}{3}$ | $(-1;\ \sqrt3)$ |
| ông láng giềng | $r=2$ và $\theta=-\frac{4\pi}{3}$ | $(-1;\ \sqrt3)$ |

Với một phần ba vòng, cosin bằng $-\frac12$ và sin bằng $\frac{\sqrt3}{2}$, nhân đôi lên thì ra đúng điểm của căn nhà gỗ. Ông láng giềng quay theo chiều ngược lại mà cũng đến cùng một tia. Ai quay thêm trước một vòng trọn thì rồi cũng đến đó. Vậy góc quay của một điểm có thể thêm bớt bao nhiêu vòng trọn cũng được. Còn ngay tại ga, khoảng cách là 0, và góc nào cũng được như nhau. Góc quay của điểm giữa không xác định.

![Hình 2. Ba cách gọi tên cho một cái mũ. Xanh dương là nhà gỗ, cam là bác giữ cáp, xanh lá là ông láng giềng.](figs/02-vi.svg)

## Những thửa cỏ giữa các vòng và các tia

Bác giữ cáp rào bãi cỏ theo cách riêng, bằng các vòng ở khoảng cách 1, 2, 3, 4 và mười hai tia. Mỗi con dê được một thửa sâu một đơn vị và rộng một phần mười hai vòng. "Con nào cũng như con nào", bác nói. Lũ dê ở các thửa bên trong không nghĩ thế.

Bước ra xa một đoạn $\Delta r$ thì dù đứng ở đâu cũng đi được $\Delta r$. Nhưng khi quay một góc nhỏ $\Delta\theta$, ta đi dọc theo đường tròn, và quãng đường là $r\cdot\Delta\theta$, ở khoảng cách 4 dài gấp bốn lần ở khoảng cách 1. Hai bước ấy vuông góc với nhau. Vậy một thửa nhỏ có diện tích gần bằng

$$r\cdot\Delta r\cdot\Delta\theta.$$

Nếu lấy $r$ là khoảng cách đến giữa thửa thì công thức còn đúng tuyệt đối. Thật vậy, mỗi thửa là phần còn lại của một hình quạt lớn, giống miếng bánh tròn, sau khi cắt bỏ một hình quạt nhỏ. Hình quạt đến vòng $b$ có diện tích $\frac12b^2\,\Delta\theta$, hình quạt đến vòng $a$ có diện tích $\frac12a^2\,\Delta\theta$. Hiệu của chúng là $\frac12(b^2-a^2)\,\Delta\theta=\frac{a+b}{2}\cdot(b-a)\cdot\Delta\theta$, mà $\frac{a+b}{2}$ chính là khoảng cách đến giữa thửa. Một đơn vị vuông là một hécta. Một phần mười hai vòng là $\frac{2\pi}{12}$, khoảng $0{,}52$.

| Thửa giữa hai vòng | Khoảng cách giữa thửa $r$ | Diện tích $r\cdot1\cdot\frac{2\pi}{12}$, hécta |
|---|---:|---:|
| 0 và 1 | 0,5 | 0,26 |
| 1 và 2 | 1,5 | 0,79 |
| 3 và 4 | 3,5 | 1,83 |

Ma trận các độ dốc ở 5.2 cũng biết hệ số này. Cột thứ nhất cho biết $x=r\cos\theta$ và $y=r\sin\theta$ thay đổi thế nào theo $r$, cột thứ hai cho biết chúng thay đổi thế nào theo $\theta$:

$$J=\begin{bmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{bmatrix}$$

Định thức là

$$\cos\theta\cdot r\cos\theta-(-r\sin\theta)\cdot\sin\theta=r(\cos^2\theta+\sin^2\theta)=r.$$

Tại chỗ cái mũ, hai cột là $(-\frac12;\ \frac{\sqrt3}{2})$ và $(-\sqrt3;\ -1)$. Khi $r$ tăng một chút, ta dời đi bấy nhiêu lần cột thứ nhất. Khi $\theta$ tăng một chút, ta dời đi bấy nhiêu lần cột thứ hai. Định thức là $\frac12+\frac32=2$, đúng bằng khoảng cách đến cái mũ.

![Hình 3. Bên trái là sổ của bác giữ cáp, các thửa trông giống hệt nhau. Bên phải là bãi cỏ. Hai thửa tô màu ở hai bên là cùng một cặp.](figs/03-vi.svg)

::: {.verse}
**Ba tin về cái mũ**

| Ba tin một chỗ mà thôi,
| Mũ nằm nguyên đó, chẳng rời một gang.
| Bước ra, đâu cũng ngang hàng,
| Bước vòng, gần ngắn, xa càng dài thêm.
:::

## Và lên cao

Thêm độ cao $z$ vào $r$ và $\theta$ thì được **tọa độ trụ**. Một khối không khí nhỏ trên thửa cỏ cao $\Delta z$, nên thể tích là $r\cdot\Delta r\cdot\Delta\theta\cdot\Delta z$.

Những người trên sông băng theo dõi khí cầu, và họ dùng hai góc quay. Họ cũng tính từ ga trên. Trước hết là khoảng cách $\rho$, đọc là rô, đo theo đường thẳng xuyên qua không khí. Tiếp theo là góc $\varphi$, đọc là phi, tính từ hướng thẳng đứng lên trời nghiêng xuống tới khí cầu. Số cuối là góc quay $\theta$ của cái bóng in trên bản đồ. Đó là **tọa độ cầu**.

Có một khí cầu ở khoảng cách $\rho=10$, lệch khỏi hướng thẳng đứng một phần mười hai vòng. Ở đây $\sin\varphi=\frac12$ và $\cos\varphi$ khoảng $0{,}866$. Vậy cái bóng cách ga $10\cdot\frac12=5$, và độ cao khoảng $8{,}66$.

Một khối không khí nhỏ ở đó lớn bao nhiêu? Khối ấy có ba cạnh vuông góc với nhau:

- ra xa: $\Delta\rho$,
- xuống dưới, dọc theo cung lớn: $\rho\cdot\Delta\varphi$,
- sang ngang: $r\cdot\Delta\theta$, với $r=\rho\sin\varphi$ là khoảng cách của cái bóng, vì khi sang ngang, khí cầu đi trên một đường tròn bằng đường tròn của cái bóng.

![Hình 4. Khí cầu, cái bóng và hai góc quay. Khối không khí nhỏ ở chỗ khí cầu được vẽ tách ra và to hơn thật rất nhiều.](figs/04-vi.svg)

Với $\Delta\rho=0{,}1$ và hai góc đều bằng $0{,}01$, các cạnh là $0{,}1$; $0{,}1$ và $0{,}05$, tức là 10, 10 và 5 mét. Thể tích khoảng 500 mét khối. Nói chung, thể tích vào khoảng

$$\rho^2\sin\varphi\cdot\Delta\rho\cdot\Delta\varphi\cdot\Delta\theta.$$

Không cần học thuộc công thức này, vì đó là tọa độ cực dùng hai lần:

- Từ $\rho$ và $\varphi$ đến $z=\rho\cos\varphi$ và $r=\rho\sin\varphi$. Bước này nằm trong mặt phẳng đứng, $\theta$ giữ nguyên, và hệ số là khoảng cách $\rho$.
- Từ $r$ và $\theta$ đến $x=r\cos\theta$ và $y=r\sin\theta$. Bước này nằm trên bản đồ, $z$ giữ nguyên, và hệ số là khoảng cách $r$.

Theo 5.2, hai bước nối tiếp thì các hệ số nhân với nhau, và $\rho\cdot r=\rho\cdot\rho\sin\varphi=\rho^2\sin\varphi$. Khi nhìn thẳng lên trời, $\varphi=0$, góc quay của cái bóng không xác định, giống như ở giữa bãi cỏ.

## Một mảnh đất, hai cách nói

Tại điểm $(3;\ 4)$, cách ga 5 đơn vị, cứ đi 100 mét về phía đông thì mặt đất cao lên 10 mét, về phía bắc thì cao lên 5 mét. Bác giữ cáp sẽ nói thế nào?

Bước ra xa một đơn vị, bác đi $\frac35$ về phía đông và $\frac45$ về phía bắc. Theo quy tắc đạo hàm của hàm hợp, độ cao tăng $10\cdot\frac35+5\cdot\frac45=6+4=10$. Khi quay, bác đi dọc đường tròn, vuông góc với đoạn thẳng nối từ ga. Đoạn ấy đi 3 về phía đông và 4 về phía bắc. Quay sang trái một phần tư vòng thì thành 4 về phía tây và 3 về phía bắc, và đó là quãng đường ứng với mỗi radian. Cột thứ hai của ma trận cũng nói thế: $-r\sin\theta=-4$ và $r\cos\theta=3$. Vậy độ cao thay đổi $-10\cdot4+5\cdot3=-25$.

Nghe thì rất dốc. Nhưng con số $-25$ tính cho cả một radian, mà ở khoảng cách 5 thì đó là một quãng đường 500 mét. Cứ 100 mét đi ngang, mặt đất thấp xuống 5 mét.

| Căn nhà gỗ nói | Bác giữ cáp nói |
|---|---|
| 10 về phía đông | 10 ra xa |
| 5 về phía bắc | $-25$ trên mỗi radian, tức $-5$ trên 100 mét |
| $10^2+5^2=125$ | $10^2+(-5)^2=125$ |

Gradient là một mũi tên trên mặt đất, và mỗi bên tách nó thành hai mảnh vuông góc với nhau. Vì vậy theo định lý Pythagoras, hai bên tìm được cùng một độ dài, $\sqrt{125}$, khoảng $11{,}2$ mét trên 100 mét. Và ta có thể quay về: 10 ra xa là $(6;\ 8)$, 5 sang phải là $(4;\ -3)$, cộng lại thành $(10;\ 5)$.

![Hình 5. Một mũi tên, hai cách tách. Xanh dương là nhà gỗ: 10 về đông và 5 về bắc. Cam là bác giữ cáp: 10 ra xa và 5 sang phải.](figs/05-vi.svg)

Bây giờ đến ngọn núi ở 5.5 với những nét vẽ lạ. Công thức của ngọn núi là $x^3-3xy^2$. Nói theo bác giữ cáp thì đó là $r^3(\cos^3\theta-3\cos\theta\sin^2\theta)$, và trong ngoặc chính là $\cos3\theta$. Thật vậy, theo công thức cosin của một tổng

$$\begin{gathered}\cos(2\theta+\theta)=\cos2\theta\cos\theta-\sin2\theta\sin\theta\\[4pt]=(\cos^2\theta-\sin^2\theta)\cos\theta-2\sin\theta\cos\theta\sin\theta\\[4pt]=\cos^3\theta-3\cos\theta\sin^2\theta\end{gathered}$$

Vậy độ cao bằng

$$r^3\cos3\theta.$$

Ta thấy ngay ba sống núi: trong một vòng quay, $3\theta$ quay ba vòng. Ra xa, độ dốc là $3r^2\cos3\theta$. Tính trên mỗi radian thì độ dốc là $-3r^3\sin3\theta$, chia cho $r$ còn $-3r^2\sin3\theta$. Các bình phương cộng lại bằng $9r^4$, vì $\cos^2+\sin^2=1$. Vậy mô hình dốc đúng $3r^2$, và góc quay đã biến mất khỏi kết quả. Trên mỗi đường tròn, mô hình dốc như nhau suốt cả vòng, trên sống núi, trong thung lũng và ở khoảng giữa. Tại $(2;\ 1)$ ta có $r^2=5$ nên độ dốc là 15, và mũi tên $(9;\ -12)$ ở 5.5 quả có độ dài $\sqrt{81+144}=15$. Với $x$ và $y$ thì phải tính nhiều hơn mới thấy được điều đó.

## Con đường đã đi

![Hình 6. Từ cái mũ đến độ dốc của một đường tròn.](figs/06-vi.svg)

Cái mũ nằm trên một cọc rào, nơi chính Oliver đã treo lên cho khỏi mất. Cậu ăn bữa trưa thứ nhất thay cho căn nhà gỗ, bữa thứ hai thay cho bác giữ cáp và bữa thứ ba thay cho ông láng giềng. Ăn xong thì no quá không đi xa được nữa, nên cả nhóm ghé vào xưởng của bác giữ cáp sau gian nhà máy. Chiếc máy có hai tay quay vẫn ở đó. Có thể xoay cả hai tay quay mà một mặt số không hề hay biết không?

## Bí mật toán học

> **Tọa độ cực.** $x=r\cos\theta$, $y=r\sin\theta$ với $r>0$. Góc quay $\theta$ có thể thêm bớt một bội của $2\pi$. Theo thứ tự $r;\ \theta$, định thức Jacobi bằng $r$.
>
> **Độ dốc.** Cho $u(x;\ y)$ khả vi và $v(r;\ \theta)=u(r\cos\theta;\ r\sin\theta)$. Khi đó
> $$\frac{\partial v}{\partial r}=\cos\theta\,\frac{\partial u}{\partial x}+\sin\theta\,\frac{\partial u}{\partial y},$$
> $$\frac{\partial v}{\partial\theta}=-r\sin\theta\,\frac{\partial u}{\partial x}+r\cos\theta\,\frac{\partial u}{\partial y},$$
> $$\lVert\nabla u\rVert^2=\Bigl(\frac{\partial v}{\partial r}\Bigr)^2+\frac{1}{r^2}\Bigl(\frac{\partial v}{\partial\theta}\Bigr)^2.$$
>
> **Tọa độ trụ.** $r;\ \theta$ và độ cao $z$, theo thứ tự này, với định thức $r$.
>
> **Tọa độ cầu.** $x=\rho\sin\varphi\cos\theta$, $y=\rho\sin\varphi\sin\theta$, $z=\rho\cos\varphi$ với $\rho>0$ và $0<\varphi<\pi$. Theo thứ tự $\rho;\ \varphi;\ \theta$, định thức bằng $\rho^2\sin\varphi$.

Ở đây $u$ là độ cao theo cách gọi của căn nhà gỗ, $v$ cũng là độ cao ấy theo cách gọi của bác giữ cáp, và $\nabla u$ là gradient trên bản đồ. $r$ là khoảng cách đến điểm giữa, còn trong không gian là đến đường thẳng đứng qua điểm giữa, và $\rho$ là khoảng cách theo đường thẳng xuyên qua không khí. Góc $\varphi$ tính từ hướng thẳng đứng lên trời, nên ngang tầm ga là một phần tư vòng, còn thẳng xuống dưới là nửa vòng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tọa độ cực | Một cái mũ, ba tin báo | Gọi tên các chỗ tính từ một điểm giữa |
| Góc quay của điểm giữa không xác định | Hướng nào cũng như hướng nào | Biết chỗ nào cách gọi tên bị hỏng |
| Hệ số $r$ | Thửa trong nhỏ, thửa ngoài lớn | Đổi các bước thành diện tích |
| Hệ số $\rho^2\sin\varphi$ | Khối không khí 10 nhân 10 nhân 5 mét | Đổi các bước thành thể tích |
| Các số đổi, độ dài gradient giữ nguyên | $10^2+5^2=10^2+(-5)^2$ | Đổi gradient sang cách gọi khác |
| Chọn đúng cách nói | $r^3\cos3\theta$ | Thấy điều $x$ và $y$ che mất |

## Thử nghĩ xem

1. Hãy gọi tên điểm $(1;\ 1)$ theo cách nói của bác giữ cáp, với hai góc quay khác nhau.
2. Một thửa nằm giữa hai khoảng cách 4 và 5, với góc quay $0{,}1$. Thửa ấy rộng bao nhiêu?
3. Tại điểm $(4;\ 3)$, mặt đất dốc lên 2 về phía đông và 1 về phía bắc. Độ dốc ra xa và độ dốc trên mỗi radian là bao nhiêu? Hãy kiểm tra độ dài của gradient.

::: {.answers}
**Lời giải.** 1. Khoảng cách là $\sqrt2$, góc là một phần tám vòng, tức $\frac{\pi}{4}$. Quay sang phải bảy phần tám vòng cũng được, tức $-\frac{7\pi}{4}$. 2. Khoảng cách đến giữa thửa là $4{,}5$, vậy diện tích là $4{,}5\cdot1\cdot0{,}1=0{,}45$. 3. Ra xa: $2\cdot\frac45+1\cdot\frac35=\frac{11}{5}$. Với mỗi radian, ta đi 3 về phía tây và 4 về phía bắc, vậy $-2\cdot3+1\cdot4=-2$. Chia cho khoảng cách 5 được $-\frac25$. Các bình phương cho $\frac{121}{25}+\frac{4}{25}=5=2^2+1^2$.
:::

## Ghi chú lịch sử

**Ai quay trước?** Isaac Newton mô tả mười loại tọa độ trong một cuốn sách về phương pháp fluxion của ông (sau này gọi là phép tính vi phân), viết khoảng năm 1671, trong đó có tọa độ cực. Nhưng mãi đến năm 1736 sách mới được in. Khi ấy Jakob Bernoulli đã công bố loại tọa độ này từ lâu, trong một tạp chí năm 1691. Nhà sử học David Eugene Smith lại cho rằng ý tưởng là của Gregorio Fontana, người mãi năm 1735 mới ra đời. Các tác giả Ý thế kỷ 18 đã dùng cái tên này. Trong tiếng Anh, tên gọi có từ năm 1816, trong bản dịch một cuốn sách giáo khoa của Lacroix.

*Nguồn: Jeff Miller, Earliest Known Uses of Some of the Words of Mathematics (P), mục "Polar coordinates".*

**Chữ nào là góc nào?** Trong sách này, $\varphi$ là góc tính từ hướng thẳng đứng, còn $\theta$ là góc quay trên bản đồ. Nhiều nhà vật lý làm ngược lại và viết $\theta$ cho góc tính từ hướng thẳng đứng. Có người còn viết $r$ thay cho $\rho$. Vì vậy, trước khi lấy một công thức từ sách khác, bạn hãy xem hình vẽ trong sách ấy đã. Bách khoa thư MathWorld liệt kê thói quen của cả chục cuốn sách và dặn rằng ở đây phải hết sức cẩn thận.

*Nguồn: Eric W. Weisstein, "Spherical Coordinates", MathWorld.*
