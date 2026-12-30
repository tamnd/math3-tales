---
title: Cuốn sổ tay của hoa tiêu
form: 2
quote: "Cái bánh ấy họ chẳng bao giờ ăn hết. Cả nhà tôi sống nhờ chỗ còn lại."
by: "Con chuột trong bếp của quán"
---

Cuốn sổ của bà Palsev đã rơi xuống sông bốn lần, và lúc này đang được hong trên bếp lò, giữa hai chiếc tất.

Sổ chỉ to bằng bao diêm. Mỗi trang ghi vài dãy số, bên cạnh là chỗ mà dãy đi về. Đó là những láng giềng của bà trong sương mù: gặp một công thức lạ, bà tìm trong sổ hai người bạn cũ, mỗi bên một người. "Bốn trang là đủ cho hầu hết các kiểu thời tiết," bà nói. "Thêm trang thứ năm thì không đút vừa túi."

Trên bàn có một cái bánh. Người ta lấy nĩa cắm vào bánh một tấm thẻ ghi nội quy của quán: *Mỗi ngày một khách. Khách ăn một nửa chỗ bánh đang có.* Khách hôm nay là Oliver, và cậu đọc tấm thẻ hai lần.

![Hình 1. Cái bánh trong những ngày đầu. Mỗi ngày người ta ăn một nửa chỗ còn lại.](figs/01-vi.svg)

## Trang một: những bạn chậm chạp

Trang đầu dễ đọc, trừ một vết dầu cá. Trên cùng là $\frac1n$, dãy này dần tới 0. Bên dưới là $\frac1{n^2}$, $\frac1{n^3}$ và cứ như thế. Các dãy ấy nằm giữa 0 và $\frac1n$, nên định lý kẹp đưa tất cả về 0. Alice nhận ngay ra đàn ngỗng.

Cuối trang là $\frac1{\sqrt n}$, và bên cạnh có ghi: *lười.* Căn $\sqrt n$ là số dương mà bình phương bằng $n$. Muốn số này nhỏ hơn 0,01 thì phải chờ đến khi $n$ lớn hơn 10 000. Nhưng rồi cũng đến. Dãy nào ở trang này cũng là 1 chia cho một số lớn lên mãi, không bị chặn.

## Trang hai: cái bánh

Sau $n$ ngày, bánh còn lại $\left(\frac12\right)^n$. Lúc đầu bánh nặng một kilôgam. Sau mười ngày còn chừng một gam, sau hai mươi ngày còn chừng một miligam, phải ăn bằng nhíp. Chuyện dãy này dần tới 0 chẳng làm ai quanh bàn ngạc nhiên.

Nhưng cạnh cái bánh có một tảng pho mát, và ở đây mỗi khách chỉ cắt một phần mười. Vậy mỗi ngày còn lại 0,9 của hôm trước. Pho mát có biến mất không? Ăn dè như thế, dễ tưởng chẳng bao giờ hết.

| Số ngày $n$ | 1 | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|
| Bánh $0{,}5^n$, làm tròn | 0,5 | 0,031 | 0,001 | 0,000001 | gần như không còn gì |
| Pho mát $0{,}9^n$, làm tròn | 0,9 | 0,59 | 0,349 | 0,122 | 0,005 |

![Hình 2. Phần còn lại của bánh và của pho mát. Pho mát chỉ cần nhiều thời gian hơn.](figs/02-vi.svg)

Nhìn bảng thì lũ chuột đáng lo thật. Nhưng có lý lẽ vẫn hơn, và lý lẽ ấy phải dùng được cho cả 0,999. Bà Palsev lật mặt sau của trang. Nhìn một thứ lớn lên dễ hơn nhìn một thứ nhỏ đi, nên bà xét $\frac1{0{,}9}=\frac{10}9$. Số này hơn 1 một chút, cụ thể là $1+\frac19$. Vậy $\left(1+\frac19\right)^n$ lớn đến đâu?

Hãy nghĩ đến tiền gửi ngân hàng. Lúc đầu có 1 đồng, và mỗi ngày được thêm một phần chín **số tiền đang có**. Trong đó lúc nào cũng có ít nhất 1 đồng ban đầu, nên mỗi ngày được thêm ít nhất $\frac19$. Sau $n$ ngày có ít nhất $1+\frac n9$. Thay $\frac19$ bằng một mức tăng $h$ bất kỳ, ta được

$$(1+h)^n\ge1+nh.$$

Đó là **bất đẳng thức Bernoulli**. Vế phải là số tiền nếu chỉ tính **lãi đơn**: ngày nào cũng thêm đúng một lượng $h$. Vế trái là số tiền khi tính **lãi kép**: phần lãi của những ngày trước cũng sinh lãi. Vế phải nhỏ hơn sự thật rất nhiều, nhưng là một láng giềng không bao giờ lớn quá.

![Hình 3. Mức tăng h = 0,25. Số tiền thật không bao giờ thấp hơn cầu thang bậc đều. (Với h = 1/9 thì trong ít ngày như thế khó thấy sự khác nhau.)](figs/03-vi.svg)

Mà cầu thang bậc đều thì vượt qua mọi con số, như chiếc bè đứt dây. Vì thế với tảng pho mát ta có

$$0{,}9^n\le\frac1{1+\frac n9}=\frac9{9+n}.$$

Vế phải dần tới 0, và pho mát bị kẹp ở giữa. Đến ngày 90, cận này hứa rằng còn không quá $\frac1{11}$. Sự thật là còn chưa đến một phần vạn. Cận khá thô, nhưng đúng cho mọi ngày.

Mẹo ấy dùng được cho mọi $r$ nằm giữa 0 và 1, vì khi đó $\frac1r$ bằng $1+h$ với một số dương $h$. Nếu $r$ âm, như $-0{,}9$, thì dấu đổi qua đổi lại, nhưng độ lớn vẫn dần tới 0. Còn bên ngoài thì sao?

| $r$ | $r^n$ làm gì |
|---|---|
| giữa $-1$ và 1 | dần tới 0 |
| 1 | mãi là 1 |
| $-1$ | nhảy: $-1,1,-1,1$ |
| lớn hơn 1 hoặc nhỏ hơn $-1$ | không bị chặn, theo Bernoulli |

::: {.verse}
**Nửa cái bánh**

| Thẻ rằng: "Ăn nửa, nửa chừa."
| Tôi ăn một nửa, ngủ trưa vẫn thèm.
| Hôm sau lại đến ăn thêm,
| Nửa còn để đó, nửa đêm chuột mò.
|
| Mười hôm, kính lúp soi dò,
| Vụn còn một hạt, gọi to đàn gà.
| Gà ăn một nửa, thật thà,
| Nửa còn phần bạn, gọi là lấy thơm.
:::

## Trang ba: những căn bậc lắng dần

Trang thứ ba có $\sqrt[n]{1000}$. Đó là số mà nhân $n$ lần với nhau thì được 1000. Với $n=3$, số ấy là 10. Với $n=10$ là khoảng 1,995, với $n=100$ khoảng 1,072, với $n=1000$ khoảng 1,007. Dãy đi về 1.

Bernoulli biết vì sao. Viết căn ấy thành $1+h$. Khi đó $1000=(1+h)^n\ge1+nh$, nên $h$ không quá $\frac{999}n$. Phải lên tới một nghìn trong $n$ bước, và khi có nhiều bước thì mỗi bước chỉ cần nhích một tí. Với số cố định nào lớn hơn 1 cũng vậy. Còn với một số nhỏ hơn 1, chẳng hạn $\frac1{1000}$, thì căn bằng 1 chia cho $\sqrt[n]{1000}$, nên cũng đi về $\frac11=1$.

![Hình 4. Các căn của 1000. Càng nhiều bước thì mỗi bước càng gần 1. Hình bắt đầu từ n = 3, vì 1000 và 31,6 cao quá khổ.](figs/04-vi.svg)

## Nửa dưới trang ba: trò kéo co

Rồi Oliver nhìn thấy $\sqrt[n]{n}$. Cậu bật cười, vì lần này số dưới dấu căn cũng lớn lên. Dấu căn kéo xuống, còn $n$ ở bên trong kéo lên, và cậu cược là $n$ thắng. Ai thua thì phải rửa bát đĩa. Mấy lần thử đầu tiên có vẻ cậu đúng.

| $n$ | 1 | 2 | 3 | 4 | 5 | 10 | 100 | 1000 |
|---|---|---|---|---|---|---|---|---|
| $\sqrt[n]n$, làm tròn | 1 | 1,414 | 1,442 | 1,414 | 1,380 | 1,259 | 1,047 | 1,007 |

Đến 3 thì dãy còn đi lên. Sau đó dãy đi xuống, xuống mãi, về 1. Oliver đi rửa bát đĩa.

![Hình 5. Dấu căn thắng. Giá trị lớn nhất ở n = 3, sau đó dãy đi xuống về phía 1.](figs/05-vi.svg)

Bernoulli có chứng minh được không? Lại viết $\sqrt[n]n=1+h$. Bernoulli cho $n\ge1+nh$, tức là $h\le\frac{n-1}n$. Số này gần bằng 1 và chẳng giúp được gì. Bernoulli đã bỏ đi phần lãi sinh ra từ lãi, mà ở đây ta lại cần đúng phần ấy.

Vậy thì nhân hết ra, trước tiên với $n=3$:

$$(1+h)(1+h)(1+h)=1+3h+3h^2+h^3.$$

Ba lần $h^2$ ấy từ đâu ra? Ở mỗi thừa số $(1+h)$ ta chọn số 1 hoặc chọn $h$, rồi nhân ba số đã chọn với nhau. Ta được $h^2$ khi chọn $h$ ở đúng hai thừa số: thứ nhất và thứ hai, thứ nhất và thứ ba, hoặc thứ hai và thứ ba. Đó là ba **cặp**, nên có ba lần $h^2$. Với $n$ thừa số thì có $\frac{n(n-1)}2$ cặp, vì có $n$ cách chọn thừa số đầu, $n-1$ cách chọn thừa số kia, và như thế mỗi cặp bị đếm hai lần. Năm thừa số cho mười cặp.

![Hình 6. Năm thừa số và mười cặp. Mỗi cặp cho một h².](figs/06-vi.svg)

Mọi phần còn lại đều dương, nên ta được phép bỏ đi:

$$n=(1+h)^n>\frac{n(n-1)}2\,h^2,\qquad\text{vậy}\qquad h^2<\frac2{n-1}.$$

Bây giờ $h$ nhỏ hơn $\sqrt{\frac2{n-1}}$, và số này dần tới 0. Với $n=201$, ta biết $h$ nhỏ hơn 0,1. (Sự thật là khoảng 0,027.) Vậy dấu căn thắng. Số cặp lớn lên cỡ $n^2$, nhanh hơn $n$.

## Trang bốn: cuộc chạy đua

Trang cuối nói về những cuộc chạy đua. Một bên là lũy thừa như $n^2$, một bên là tăng theo cấp số nhân như $2^n$. Bên nào dẫn trước? Hãy nhìn thương $\frac{n^2}{2^n}$:

| $n$ | 1 | 2 | 3 | 4 | 5 | 10 | 20 |
|---|---|---|---|---|---|---|---|
| $\frac{n^2}{2^n}$ | 0,5 | 1 | 1,125 | 1 | khoảng 0,78 | khoảng 0,098 | khoảng 0,0004 |

![Hình 7. Thương lúc đầu đi lên, và sau n = 3 thì cấp số nhân vượt lên.](figs/07-vi.svg)

Lần này lúc đầu dãy cũng đi sai hướng. Nhưng rồi $2^n$ thắng, và lý do vẫn là chuyện chọn thừa số. Trong $2^n=(1+1)^n$, ta chọn ba thừa số thay vì hai. Có $\frac{n(n-1)(n-2)}6$ **bộ ba** như thế, chẳng hạn với $n=10$ là 120, mà $2^{10}=1024$ thì lớn hơn. Số bộ ba lớn lên cỡ $n^3$, nhanh hơn $n^2$. Vì thế $\frac{n^2}{2^n}$ dần tới 0. Với số mũ cao hơn thì chọn nhiều thừa số hơn, và phép tính nằm trong phần bí mật toán học ở dưới.

Cái hướng sai ấy có thể kéo dài bao lâu? Bà Palsev có thêm một dòng cho câu hỏi này, gạch chân hẳn hoi: $\frac{n^{10}}{1{,}1^n}$. Ở $n=10$ thương này khoảng 4 tỉ. Thương đi lên cho đến $n=105$, và ở đó là khoảng 7 triệu tỉ. Đó là đỉnh. Ở $n=300$ thương vẫn còn khoảng 2 nghìn tỉ, tức là 0,03 phần trăm của đỉnh. Ở $n=1000$, thương chỉ còn khoảng 0,000000000004.

![Hình 8. Thương của lũy thừa mười và 1,1ⁿ, tính theo phần trăm của đỉnh ở n = 105. Xa đỉnh thì giá trị vẫn là những số khổng lồ, nhưng nhỏ so với đỉnh.](figs/08-vi.svg)

Vậy một cái bảng dài một trăm dòng vẫn có thể chỉ sai hướng. Chứng minh thì nói về mọi $n$.

## Dùng cuốn sổ thế nào

Hãy lấy $\frac{3\cdot2^n+n^2}{2^n+5}$. Bên chạy nhanh nhất là $2^n$, nên ta chia cho số ấy:

$$\frac{3+\frac{n^2}{2^n}}{1+5\cdot\left(\frac12\right)^n}\to\frac{3+0}{1+0}=3.$$

Trang bốn lo cho tử số, trang hai lo cho mẫu số, và các quy tắc của dây phơi làm nốt phần còn lại. Nhiều giới hạn của thương được tìm ra như thế: tìm phần lớn nhanh nhất rồi chia cho phần ấy.

## Con đường đã đi

![Hình 9. Bốn trang sổ, và hai cái mẹo dùng để chứng minh.](figs/09-vi.svg)

Bernoulli chỉ tính lãi đơn, và như thế là đủ cho lũy thừa và cho căn của một số cố định. Với $\sqrt[n]n$ và với các cuộc đua thì ta đếm cặp, đếm bộ ba hoặc nhiều hơn nữa. Những số hạng đầu của một dãy không chứng minh được gì về giới hạn.

Sau trang bốn hóa ra vẫn còn một thứ. Đó là tấm bìa, và trên bìa có thêm một ngọn đèn, viết bằng bút chì. Bên cạnh không có con số nào, chỉ có một mũi tên chỉ lên trời và dòng chữ: *Tôi treo đèn này lên một cái diều.* Một ngọn đèn không đến gần chỗ nào cả thì đi về đâu?

## Bí mật toán học

> **Bốn trang sổ.** Với $k=1,2,3,\ldots$ cố định và các số cố định $r$ và $c>0$:
>
> $$\frac1{n^k}\to0,\qquad r^n\to0\ \text{ nếu }|r|<1,$$
>
> $$\sqrt[n]c\to1,\qquad\sqrt[n]n\to1,$$
>
> $$\frac{n^k}{r^n}\to0\ \text{ nếu }r>1.$$
>
> **Bất đẳng thức Bernoulli.** Với $h\ge0$ và $n=1,2,3,\ldots$
>
> $$(1+h)^n\ge1+nh.$$

Cách đọc ký hiệu: $r^n$ là tích của $n$ số $r$. Căn $\sqrt[n]c$ là số dương mà lũy thừa bậc $n$ bằng $c$. Số $k$ đứng yên, còn $n$ chạy. Trong $n^k$ số chạy nằm ở dưới, trong $r^n$ số chạy nằm ở trên, và điều đó quyết định cuộc đua.

**Chứng minh bất đẳng thức Bernoulli.** Với $n=1$, cả hai vế là $1+h$. Nếu bất đẳng thức đúng với $n$ thì nhân hai vế với $1+h$:

$$(1+h)^{n+1}\ge(1+nh)(1+h)=1+(n+1)h+nh^2\ge1+(n+1)h.$$

**Chứng minh cho** $r^n$. Với $r=0$ thì mọi số hạng bằng 0. Nếu không, viết $\frac1{|r|}=1+h$ với $h>0$. Khi đó $|r^n|=\frac1{(1+h)^n}\le\frac1{1+nh}<\frac1{nh}$, và số này dần tới 0.

**Chứng minh cho** $\sqrt[n]c$. Nếu $c\ge1$ thì căn bằng $1+h_n$ với $0\le h_n\le\frac{c-1}n\to0$. Nếu $c<1$ thì $\frac1c>1$, và $\sqrt[n]c$ là số một chia cho $\sqrt[n]{1/c}$, nên đi về $\frac11=1$.

**Chứng minh cho** $\frac{n^k}{r^n}$. Viết $r=1+h$. Lấy tất cả các tích có $k+1$ lần $h$, ta được, với $n>2k$,

$$r^n>\frac{n(n-1)\cdots(n-k)}{(k+1)!}\,h^{k+1}>\left(\frac n2\right)^{k+1}\frac{h^{k+1}}{(k+1)!},$$

vì mỗi thừa số trong $k+1$ thừa số đều lớn hơn $\frac n2$. Vậy $\frac{n^k}{r^n}$ nhỏ hơn một số cố định chia cho $n$. Ở đây $(k+1)!$ là $1\cdot2\cdots(k+1)$, số cách xếp thứ tự $k+1$ vật. Ta chia cho số ấy, vì cùng $k+1$ thừa số có thể được chọn lần lượt theo ngần ấy thứ tự.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $r^n\to0$ khi $\lvert r\rvert<1$ | Nửa cái bánh, một phần mười pho mát | Thấy rằng cứ bớt đi một phần cố định thì cuối cùng sẽ hết |
| Bất đẳng thức Bernoulli | Cầu thang bậc đều | Đổi sự tăng trưởng thành một láng giềng dễ tính |
| $\sqrt[n]c\to1$ | Lên 1000 bằng nhiều bước nhỏ | Bỏ qua một thừa số cố định dưới dấu căn |
| $\sqrt[n]n\to1$ | Trò kéo co | Biết rằng dấu căn khỏe hơn $n$ |
| Các cặp thừa số | Năm điểm và mười đoạn nối | Có thêm sức khi Bernoulli quá yếu |
| $\frac{n^k}{r^n}\to0$ | Đỉnh ở 105, rồi đi xuống 0 | Biết ai thắng, mặc cho lúc đầu ra sao |

## Thử nghĩ xem

1. Sau bao nhiêu ngày thì Bernoulli hứa rằng pho mát còn chưa đến 0,01? Thật ra thì từ ngày nào? (Hãy dùng máy tính bỏ túi.)
2. Dãy $\sqrt[n]{5n}$ đi về đâu?
3. Dãy $\frac{n^3+2^n}{3^n}$ đi về đâu?

::: {.answers}
**Lời giải.** 1. Cận $\frac9{9+n}$ nhỏ hơn 0,01 khi $n$ lớn hơn 891, tức là từ ngày 892. Thật ra thì đã đúng từ ngày 44: $0{,}9^{43}$ khoảng 0,0108 còn $0{,}9^{44}$ khoảng 0,0097. 2. Dãy bằng $\sqrt[n]5\cdot\sqrt[n]n$, cả hai phần đều đi về 1, nên dãy đi về 1. 3. Tách ra: $\frac{n^3}{3^n}+\left(\frac23\right)^n$. Trang bốn và trang hai đưa cả hai phần về 0, nên dãy dần tới 0.
:::

## Ghi chú lịch sử

**Cuốn sách chỉ còn lại lời khoe.** Omar Khayyam sống ở Ba Tư cách đây khoảng chín trăm năm. Ông nổi tiếng nhờ thơ, nhưng trong cuốn đại số của mình ông còn nhắc đến một công trình khác. Ở đó ông đã chỉ ra cách tìm căn bậc bốn, bậc năm, bậc sáu và cứ thế "đến độ dài bất kỳ". Ông nói thêm rằng việc này "trước nay chưa ai làm". Công trình ấy đã thất lạc. Các nhà sử học cho rằng ông đã dùng khai triển của $(1+h)^n$ thành mọi tích có thể có, đúng cái khai triển mà bà Palsev lấy ra các cặp.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Omar Khayyam", MacTutor History of Mathematics Archive, University of St Andrews.*

**Cuộc đua giữa người và lương thực.** Năm 1798, Thomas Malthus viết rằng dân số, nếu không bị kìm lại, tăng theo cấp số nhân, còn lương thực chỉ tăng theo cấp số cộng. Ông lấy nước Anh với 7 triệu dân và cho dân số tăng gấp đôi sau mỗi 25 năm: 14, 28, 56, 112 triệu. Với lương thực, ông chỉ cho thêm mỗi lần một lượng như nhau, đủ nuôi 14, 21, 28, 35 triệu người. Phần toán trong cuộc đua này là cầu thang của Bernoulli, và phần ấy đúng. Các giả thiết thì kém chắc chắn hơn. Từ đó đến nay mùa màng đã tăng nhanh hơn nhiều so với ông nghĩ, và ở nhiều nước các gia đình đã ít con hơn.

*Nguồn: T. R. Malthus, "An Essay on the Principle of Population", 1798, Project Gutenberg.*
