---
title: Cái lỗ trong quả cầu tuyết
form: 2
quote: "Đèn này tốt lắm. Theo bài tính của tớ thì nó tối om, nhưng nhờ nó tớ mới đọc được bài tính."
by: "Oliver, trước nhà người coi suối"
---

Oliver phải đưa tờ giấy lại sát chiếc đèn mới đọc được trên đó rằng chiếc đèn không sáng.

Chiếc đèn đặt trên ghế dài trước nhà người coi suối. Đó là một quả cầu tuyết, từ tâm ra tới mặt ngoài là hai đề-xi-mét. Bên trong rỗng, từ tâm tới lớp tuyết là một đề-xi-mét, và giữa khoang rỗng có một ngọn nến đang cháy. Ở dưới chân sông băng, tới tháng Năm vẫn còn đủ tuyết để làm những chiếc đèn như thế. Oliver muốn biết có bao nhiêu ánh sáng đi qua lớp vỏ của đèn, và cậu đang có một định lý mới cho những việc loại này. Bên trong sinh ra bao nhiêu thì qua lớp vỏ đi ra bấy nhiêu. Trong tuyết không có ánh sáng nào sinh ra. Vậy qua lớp vỏ là $0$.

![Hình 1. Chiếc đèn tuyết trên ghế dài. Oliver đọc kết quả của mình dưới ánh đèn ấy.](figs/01-vi.svg)

Dưới kết quả, cậu đã đóng dấu và ký tên. Nhưng trên mặt giấy, ánh sáng cứ vàng và ấm.

## Qua mặt cầu nào cũng như nhau

Ánh sáng đi đường thì ra sao? Từ ngọn lửa, nó đi thẳng ra mọi phía. Ta chọn đơn vị sao cho ở khoảng cách $1$ nó mạnh $1$. Ở xa gấp đôi, cũng từng ấy ánh sáng phải phủ một mặt cầu rộng gấp bốn. Vậy ở đó nó chỉ còn mạnh một phần tư. Ở khoảng cách $r$, độ mạnh là $1/r^2$. Ta coi như tuyết cho mọi ánh sáng đi qua. Tuyết thật thì nuốt mất một phần.

| Mặt cầu quanh ngọn lửa, bán kính | Diện tích | Độ mạnh của ánh sáng | Ánh sáng qua mặt cầu |
|---:|---:|---:|---:|
| $1$ | $4\pi$ | $1$ | $4\pi$ |
| $2$ | $16\pi$ | $\frac14$ | $4\pi$ |
| $3$ | $36\pi$ | $\frac19$ | $4\pi$ |
| $10$ | $400\pi$ | $\frac1{100}$ | $4\pi$ |

![Hình 2. Cùng một phần ánh sáng đi qua ô cửa ở khoảng cách 1 rồi qua ô cửa ở khoảng cách 2. Ô thứ hai rộng gấp bốn, và mỗi phần tư của nó nhận một phần tư ánh sáng.](figs/02-vi.svg)

Vậy qua lớp vỏ của đèn có $4\pi$, khoảng $12{,}57$, chứ không phải $0$.

Thế thì Oliver tính sai về tuyết chăng? Mũi tên dài $1/r^2$ chỉ ra xa tâm là $\mathbf F=\frac1{r^3}(x;y;z)$. Ta chỉ cho $x$ thay đổi. Từ $r^2=x^2+y^2+z^2$ suy ra $2r\,\frac{\partial r}{\partial x}=2x$, nên $r$ thay đổi với tốc độ $\frac xr$. Theo quy tắc đạo hàm của tích, con số đầu tiên của mũi tên khi đó thay đổi với tốc độ

$$\frac{\partial}{\partial x}\,\frac x{r^3}=\frac1{r^3}-\frac{3x}{r^4}\cdot\frac xr=\frac1{r^3}-\frac{3x^2}{r^5},$$

với $y$ và $z$ cũng vậy, chỉ thay bằng $y^2$ và $z^2$. Tổng là $\frac3{r^3}-\frac{3r^2}{r^5}=0$. Độ phân kỳ đúng là bằng $0$ ở mọi chỗ trong tuyết. Chỗ ấy Oliver đã tính đúng.

## Lớp tuyết có hai lớp vỏ

Alice tìm ra chỗ sai, nhờ một cái thìa. Cô khoét một lỗ trên đèn, rồi bảo Oliver lấy ngón tay chỉ xem tuyết hết ở đâu. Cậu đưa tay một vòng ở mặt ngoài. Cô liền đút ngón tay cậu vào khoang rỗng. Ở đó cũng hết tuyết.

Định lý nói về lớp vỏ của một khối. Khối ở đây là phần tuyết, vì chỉ ở đó trường mới tốt. Ngay tại ngọn lửa, $1/r^2$ không có giá trị, nên không được để ngọn lửa nằm trong khối. Mà phần tuyết thì có một lớp vỏ ngoài và một lớp vỏ trong. Ở cả hai, mũi tên $\mathbf n$ phải chỉ ra khỏi tuyết. Ở vỏ ngoài, đó là hướng rời xa ngọn nến. Ở vỏ trong, đó là hướng vào khoang rỗng, về phía ngọn nến.

| Lớp vỏ | Ra khỏi tuyết nghĩa là | Diện tích | Ánh sáng theo $\mathbf n$ | Thông lượng |
|---|---|---:|---:|---:|
| ngoài, bán kính $2$ | rời xa ngọn nến | $16\pi$ | $+\frac14$ | $+4\pi$ |
| trong, bán kính $1$ | về phía ngọn nến | $4\pi$ | $-1$ | $-4\pi$ |
| cả hai | | | | $0$ |

![Hình 3. Lớp tuyết cắt qua giữa. Ánh sáng màu vàng. Ở vỏ ngoài, các mũi tên n cùng chiều với ánh sáng, ở vỏ trong chúng ngược chiều với nó.](figs/03-vi.svg)

Vậy số $0$ của Oliver cho biết bản thân lớp tuyết góp thêm bao nhiêu ánh sáng. Qua vỏ trong có $4\pi$ đi vào, qua vỏ ngoài cũng đúng $4\pi$ ấy đi ra.

## Chiếc que ra khỏi tuyết hai lần

Với một khối có khoang rỗng, định lý có còn đúng không? Ở truyện trước, ta phải đòi hỏi mỗi que vào một lần và ra một lần. Ở đây, một chiếc que đi qua tâm vào trong tuyết, ra khỏi tuyết ở khoang rỗng, lại vào, rồi ra lần thứ hai.

Ta hãy xem chuyện này với một trường mà trong tuyết độ phân kỳ khác $0$. Lấy một trường cũng đi thẳng ra xa tâm, nhưng với độ mạnh $r^3$, tức là $\mathbf F=r^2(x;y;z)$. Trên chiếc que từ tây sang đông qua tâm, tốc độ về phía đông là $x^3$. Tuyết bắt đầu hoặc kết thúc ở bốn chỗ, tại $x$ bằng $-2$, $-1$, $1$ và $2$.

| Chỗ que cắt mặt tuyết | $x=-2$ | $x=-1$ | $x=1$ | $x=2$ |
|---|---:|---:|---:|---:|
| Tốc độ về phía đông, $x^3$ | $-8$ | $-1$ | $1$ | $8$ |
| Ra khỏi tuyết là về phía | tây | đông | tây | đông |
| Tính theo chiều ra | $8$ | $-1$ | $-1$ | $8$ |

![Hình 4. Một chiếc que cắt mặt tuyết ở bốn chỗ. Phía trên là lớp tuyết cắt qua giữa. Phía dưới, trong mỗi khúc tuyết, tốc độ về phía đông tăng thêm 7.](figs/04-vi.svg)

Tính theo chiều ra, bốn chỗ ấy cho $8-1-1+8=14$. Còn bên trong tuyết? Ở khúc phía tây, tốc độ tăng từ $-8$ tới $-1$, tức là tăng $7$. Ở khúc phía đông, nó tăng từ $1$ tới $8$, lại là $7$. Cộng lại được $14$. Mỗi khúc que nằm trong tuyết tự tuân theo định lý cơ bản của giải tích, và khoảng trống ở giữa không làm phiền gì nó. Trong khoang rỗng trường ra sao, không ai cần biết.

Giờ tới cả lớp tuyết. Ở vỏ ngoài, độ mạnh là $8$, nên thông lượng là $8\cdot16\pi=128\pi$. Ở vỏ trong là $-1\cdot4\pi$. Cộng lại được $124\pi$. Độ phân kỳ là $r^2+2x^2+r^2+2y^2+r^2+2z^2=5r^2$. Một lớp tuyết mỏng ở khoảng cách $r$ có diện tích $4\pi r^2$, nên bên trong sinh ra

$$\int_1^2 5r^2\cdot4\pi r^2\,dr=4\pi\,(2^5-1^5)=124\pi.$$

Hai cách cho cùng một số. Một khối có thể có nhiều khoang rỗng, và một chiếc que có thể vào ra nhiều lần. Chỉ cần số khúc là hữu hạn.

::: {.verse}
**Chiếc đèn tối om**

| Tuyết đâu có cháy bao giờ,
| Vậy đèn phải tối, trong tờ giấy đây.
| Cậu ngồi đọc kỹ, lạ thay,
| Mà đèn vẫn rọi sáng đầy hai tay.
| Hỏi vì sao sáng thế này,
| Vỏ trong nhận lấy, trao ngay vỏ ngoài.
:::

## Con mèo bằng tuyết

Oliver không giận lâu. Cậu làm thêm đèn với những hình khác. Chiếc thứ hai là một hình lập phương, chiếc thứ ba là một con mèo có hai tai nhọn, Euclid làm mẫu mà chẳng ai hỏi ý nó.

Có bao nhiêu ánh sáng đi ra qua lớp vỏ của con mèo tuyết? Cộng trên hai cái tai thì khó lắm. Nhưng ta hãy đặt một mặt cầu nhỏ quanh ngọn lửa, rồi chỉ nhìn phần tuyết nằm giữa mặt cầu ấy và vỏ con mèo. Ở đó độ phân kỳ bằng $0$. Vậy cái gì vào qua mặt cầu nhỏ thì ra qua con mèo, tức là $4\pi$. Với mọi vỏ kín có ngọn lửa ở bên trong đều thế cả.

Với hình lập phương có ngọn lửa ở chính giữa, ta còn được cả con số cho một mặt. Sáu mặt như nhau, nên mỗi mặt nhận $\frac{4\pi}6$, khoảng $2{,}09$. Vậy mà trên một mặt, ánh sáng không mạnh đều. Nếu cạnh là $2$ thì ở giữa mặt, phần ánh sáng đi thẳng ra là $1$, còn ở gần đỉnh chỉ khoảng $0{,}19$.

Nếu đặt ngọn nến lên ghế, bên cạnh con mèo, thì trường tốt ở khắp con mèo. Khi ấy phía này có bao nhiêu ánh sáng đi vào thì phía kia có bấy nhiêu đi ra, và tổng bằng $0$.

![Hình 5. Hình lập phương và con mèo có ngọn lửa ở trong đều cho ra một lượng như nhau. Trong con mèo có vẽ mặt cầu nhỏ quanh ngọn lửa. Khi ngọn lửa ở bên cạnh thì tổng của con mèo là 0.](figs/05-vi.svg)

Giờ ta kê được những điều phải xem trước khi dùng định lý.

| Khối và trường | Dùng định lý được không? | Vì sao |
|---|---|---|
| hình lập phương, trường tốt | được | mỗi que vào một lần và ra một lần, còn các cạnh không có diện tích |
| lớp tuyết giữa hai mặt cầu, ánh sáng ngọn nến | được | tính cả hai lớp vỏ, ở mỗi lớp $\mathbf n$ chỉ ra khỏi tuyết |
| cả quả cầu kể cả ngọn lửa | không | trường không tốt tại ngọn lửa, mà $4\pi$ khác $0$ |
| toàn bộ không gian ngoài mặt cầu bán kính $1$ | không | nó trải ra vô tận, ánh sáng không bao giờ ra qua một lớp vỏ: $-4\pi$ khác $0$ |

Với các khối trong chương này, ta nhìn thấy được các que chạy qua chúng ra sao. Có những khối uốn lượn nhiều tới mức một chiếc que nào đó phải vào ra vô số lần, và với chúng thì chứng minh của ta không nói được gì. Định lý vẫn đúng cho cả những khối ấy, nếu lớp vỏ gồm hữu hạn mảnh trơn. Điều này ở đây ta chấp nhận mà không chứng minh. Chứng minh thuộc về quyển G4.

Hai mép được tính với dấu trái nhau thì ta đã gặp rồi, ở bể thứ hai của người coi suối. Quanh cái lỗ, rot bằng $0$, còn tổng dọc theo mỗi vành bao quanh lỗ là $2\pi$. Dải hình khuyên giữa hai vành như thế có hai mép. Nếu đi sao cho dải luôn ở bên trái thì hai mép cho $2\pi-2\pi=0$.

![Hình 6. Bên trái là dải nằm giữa hai vành trong bể, bên phải là lớp tuyết giữa hai mặt cầu quanh ngọn nến. Mép trong và vỏ trong được tính với dấu ngược lại.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ chiếc đèn tối om tới những điều phải xem trước.](figs/07-vi.svg)

Sáng hôm sau, mấy chiếc đèn đã mỏng đi, con mèo mất một bên tai. Người coi suối thì không còn nghĩ tới ánh sáng nữa. Bà kể rằng phía sau nhà có một vùng đất mà từ mùa xuân tới mùa thu không ai được vào, vì sếu làm tổ ở đó. Bà chỉ được đi vòng quanh. Có tám dòng nước cắt qua rìa vùng đất, và bà đã đo từng dòng một. Ta nói được gì về một vùng đất khi chỉ biết lớp vỏ của nó?

## Bí mật toán học

> Cho $E$ là một khối đóng và bị chặn. Cho lớp vỏ $\partial E$ của nó gồm hữu hạn mặt kín, mỗi mặt gồm hữu hạn mảnh trơn, và $\mathbf n$ ở mọi nơi đều chỉ ra khỏi $E$, trên vỏ của một khoang rỗng thì chỉ vào khoang ấy. Cho $\mathbf F$ có các đạo hàm riêng cấp một liên tục trên một miền mở chứa $E$.
>
> **Định lý Gauss:** $$\iint_{\partial E}\mathbf F\cdot\mathbf n\,dS=\iiint_E\operatorname{div}\mathbf F\,dV.$$
>
> **Nguồn ở giữa:** với $\mathbf F=\dfrac{(x;y;z)}{r^3}$ và $r=\sqrt{x^2+y^2+z^2}$, ta có $\operatorname{div}\mathbf F=0$ ở mọi điểm khác $0$. Thông lượng đi ra qua một vỏ kín là $4\pi$ nếu $0$ nằm bên trong, và là $0$ nếu $0$ nằm bên ngoài.

Đóng và bị chặn nghĩa là khối chứa cả lớp vỏ của nó và nằm gọn trong một quả cầu lớn nào đó. Nếu $0$ nằm ngay trên vỏ thì câu thứ hai không nói gì. Ta đã chứng minh định lý cho những khối mà các que theo ba hướng cắt thành hữu hạn khúc, còn với mọi khối khác thì ta chấp nhận.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai lớp vỏ | Ngón tay Oliver trong khoang rỗng | Tính đủ mọi phần của biên, mỗi phần với dấu đúng |
| Chiếc que cắt mặt tuyết bốn lần | $8-1-1+8$ | Thấy vì sao định lý vẫn đúng khi khối có khoang rỗng |
| Cắt bỏ chỗ xấu | Mặt cầu nhỏ quanh ngọn lửa | Dùng được định lý dù trường hỏng ở một chỗ |
| Qua vỏ nào cũng như nhau | Con mèo tuyết có ngọn nến | Thay một lớp vỏ khó bằng một mặt cầu |

## Thử nghĩ xem

1. Oliver đặt hai ngọn nến như nhau cạnh nhau trong khoang rỗng của con mèo. Có bao nhiêu ánh sáng đi ra qua lớp vỏ? Nếu một ngọn đặt trên ghế thì sao?
2. Một lớp nằm giữa hai mặt cầu bán kính $1$ và $3$. Hãy dùng trường $(x;y;z)$ có độ phân kỳ $3$ và cả hai lớp vỏ để tìm thể tích của nó.
3. Có người bảo: thông lượng qua lớp vỏ bằng $0$, vậy bên trong không chỗ nào sinh ra ánh sáng. Có đúng thế không?

::: {.answers}
**Lời giải.** 1. Hai trường của hai ngọn nến được cộng vào nhau, thông lượng cũng vậy: $8\pi$. Nếu một ngọn ở ngoài thì nó cho $0$, ngọn kia cho $4\pi$. 2. Ở vỏ ngoài, trường đi ra với độ mạnh $3$ qua diện tích $36\pi$, được $108\pi$. Ở vỏ trong là $-1$ nhân với $4\pi$. Cộng lại là $104\pi$, và thể tích bằng một phần ba, $\frac{104}3\pi$. 3. Không. Tổng bằng $0$, nhưng có thể một chỗ sinh ra ánh sáng còn chỗ khác nuốt đi đúng bằng ấy. Lớp vỏ chỉ cho biết tổng.
:::

## Ghi chú lịch sử

**Một định lý nhiều cha.** Trong một cuốn sách về lý thuyết thế năm 1929, O. D. Kellogg thêm một ghi chú về tên gọi của định lý này. Ông viết rằng người ta gọi nó theo tên Gauss hoặc Green, nhưng một cách đổi tích phân tương tự đã có ở Lagrange trong các năm 1760 và 1761. Gauss viết rõ hơn vào năm 1813. Năm 1828 tới lượt George Green, người làm việc trong cối xay gió của cha ở gần Nottingham và tự học toán ở tầng trên cùng của cối xay. Ông cho in bài luận của mình cho 51 người đặt mua trước. Theo những người viết tiểu sử ông, phần lớn trong số họ khó mà hiểu được một chữ nào.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (D)", và J. J. O'Connor cùng E. F. Robertson, "George Green", MacTutor History of Mathematics.*
