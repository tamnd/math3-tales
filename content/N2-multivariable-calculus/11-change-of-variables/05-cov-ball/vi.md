---
title: Trả cước cho những cái góc
form: 2
quote: "Bên trong: một quả cầu, rất nhiều rơm, không có mèo. Tôi đã xem lại hai lần."
by: "Người đo băng, viết trên nắp thùng gỗ"
---

Nhà vô địch cuộc đua sắp đi xa. Người đo băng có cô em gái ở dưới thung lũng, sắp tới sinh nhật cô, và cô xin chị một quả cầu từ hồi lên sáu. Thế là tối hôm ấy, trên bàn có một cái thùng gỗ vuông vức, còn rơm thì nằm ở mọi chỗ khác.

Bưu điện ở vùng sông băng tính cước theo thể tích chứ không theo cân nặng. Họ lấy bán kính quả cầu làm đơn vị, và cứ mỗi hộp có ba cạnh $1$, $1$ và $1$ thì thu một đồng. Quả cầu rộng $2$, nên thùng dài $2$, rộng $2$, cao $2$, và trên tem cước ghi $8$ đồng. Nhưng chính quả cầu chỉ có thể tích $\frac43\pi$, tức là $4{,}19$. "Bác gửi một quả cầu hết bốn đồng," người đo băng nói, "và gửi mấy cái góc hết gần bốn đồng nữa."

Mèo Euclid đã ngồi trong một góc thùng từ lâu. Alice nhìn nó và nhớ lại câu hỏi của mình sau cuộc đua. Hình tròn là quả cầu có hai chiều. Vậy quả cầu có bốn chiều là cái gì, và bưu điện sẽ đòi bao nhiêu tiền?

## Một danh sách thay cho hình vẽ

Hãy bắt đầu từ thứ nhìn thấy được. Quả cầu có một chiều là cái que: mọi chỗ cách điểm giữa không quá $1$, nên que dài $2$ và lấp kín thùng của nó. Với hai chiều thì đó là hình tròn, và cái thùng là hình vuông. Với ba chiều thì đó là quả cầu trên bàn.

![Hình 1. Cái que, hình tròn và quả cầu, mỗi thứ trong thùng của mình. Càng nhiều chiều thì phần thừa càng nhiều.](figs/01-vi.svg)

| Số chiều | Thể tích hình cầu | Thể tích thùng | Tỉ lệ |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 100 % |
| 2 | 3,14 | 4 | 78,5 % |
| 3 | 4,19 | 8 | 52,4 % |

Quanh bàn không ai vẽ nổi chiều thứ tư, và Oliver cho rằng thế là hết chuyện. Cái gì không vẽ được thì cũng chẳng gửi bưu điện được. Nhưng lúc tính, ta có dùng tới hình vẽ bao giờ đâu. Một chỗ trên sàn là một danh sách hai con số, một chỗ trong nhà là một danh sách ba con số, và bình phương khoảng cách tới tâm là tổng các bình phương của chúng. Vậy ta cứ nói thẳng ra điều mình muốn. Một chỗ có bốn chiều là một danh sách $(a;b;c;d)$. **Hình cầu** bán kính $1$ gồm mọi danh sách có

$$a^2+b^2+c^2+d^2\le1$$

Thể tích của nó được đo như từ trước tới nay. (Với một chiều, thể tích nghĩa là chiều dài, với hai chiều thì là diện tích.) Một cái hộp nhỏ có bao nhiêu chiều thì có bấy nhiêu cạnh, và thể tích của hộp là tích của tất cả các cạnh. Ta xếp những hộp như thế vào hình cầu, lấy hộp nhỏ dần, rồi cộng lại. Theo Chương 10 thì có thể cộng lần lượt: trước hết cộng theo vài con số, trong khi giữ yên các số khác, rồi mới cộng theo các số kia.

Oliver đoán luôn. Từ $2$ lên $3{,}14$ rồi lên $4{,}19$, mỗi lần tăng khoảng một. Vậy bốn chiều thì khoảng $5{,}2$, còn mười chiều thì khoảng mười một.

## Dựng hình cầu từ một hình tròn

Alice tìm một lối đi tới quả cầu mà không phải nghĩ tới ba chiều cùng lúc. Cô đặt quả cầu bên trên cái bóng của nó dưới sàn, một hình tròn bán kính $1$. Lấy một chỗ trong hình tròn, cách tâm một khoảng $r$. Ngay trên và dưới chỗ ấy là một cái que bằng gỗ. Một nửa que dài $h$, với $r^2+h^2=1$, nên cả que dài $2\sqrt{1-r^2}$.

![Hình 2. Bên trái: quả cầu bổ qua tâm, với các que dựng trên sàn của nó. Bên phải: sàn nhìn từ trên xuống. Mọi chỗ trên cùng một vòng đều mang que dài như nhau.](figs/02-vi.svg)

Mà cái que cũng là một quả cầu, chỉ có một chiều. Bán kính của nó không phải $1$ mà là $\sqrt{1-r^2}$, vì trong số $1$ được phép, chỗ ấy đã dùng mất $r^2$. Nhiều chiều hơn thì cũng làm y như thế. Hãy giữ yên $a$ và $b$, với $a^2+b^2=r^2$. Khi đó hai số còn lại của danh sách phải thỏa mãn

$$c^2+d^2\le1-r^2$$

Vậy trên mỗi chỗ của hình tròn lại dựng một hình tròn thứ hai, bán kính $\sqrt{1-r^2}$, diện tích $\pi\,(1-r^2)$.

![Hình 3. Bản đồ của hình cầu bốn chiều. Trên mỗi chỗ của hình tròn lớn có một hình tròn nhỏ, ở đây vẽ bên cạnh chỗ của nó và thu lại còn một phần ba.](figs/03-vi.svg)

Mọi chỗ trên cùng một vòng mang diện tích bằng nhau, nên ta cộng theo vòng, với hệ số $r$:

$$2\pi\int_0^1\pi\,(1-r^2)\,r\,dr=2\pi^2\left(\frac12-\frac14\right)=\frac{\pi^2}2\approx4{,}93$$

Vậy là tốn cước hơn quả cầu trên bàn, nhưng vẫn kém số Oliver đoán hơn một phần tư đồng. Cậu bảo kiểu gì bưu điện cũng làm tròn lên.

Với năm chiều thì trên mỗi chỗ có một quả cầu. Bán kính của nó là $q=\sqrt{1-r^2}$, và một quả cầu kéo giãn $q$ lần theo cả ba chiều thì có thể tích gấp $q\cdot q\cdot q$ lần. Đó là hệ số của ngày đầu tiên. Với $n$ chiều thì trên mỗi chỗ có một hình cầu $n-2$ chiều, và thể tích của nó bằng $q^{n-2}$ lần hình cầu bán kính $1$. Gọi thể tích của hình cầu bán kính $1$ ấy là $B_{n-2}$. Khi đó

$$B_n=B_{n-2}\cdot2\pi\int_0^1(1-r^2)^{\frac{n-2}2}\,r\,dr$$

Tổng ở vế phải dễ tính là nhờ chữ $r$ nhỏ mà các vòng đem lại. Thiếu nó thì tính khó hơn nhiều. Có nó thì ta biết ngay một nguyên hàm, tức là một hàm có đúng độ dốc ấy. Đó là $-\frac1n(1-r^2)^{\frac n2}$. Tại $r=1$ hàm này bằng $0$, tại $r=0$ nó bằng $-\frac1n$, nên tổng là $\frac1n$:

$$B_n=\frac{2\pi}n\cdot B_{n-2}$$

Mỗi bước đi qua hai chiều. Hãy thử với $n=3$: $\frac{2\pi}3\cdot2=\frac43\pi$, đúng như khi ta dùng góc ngả và góc quay. Với năm chiều thì được $\frac{2\pi}5\cdot\frac43\pi=\frac{8\pi^2}{15}\approx5{,}26$.

## Dãy số dài

Alice viết tiếp các con số cho tới khi kín mặt sau tờ tem cước. Số chiều lẻ thì đi từ $2$, số chiều chẵn thì đi từ $\pi$.

| Số chiều | $2\pi/n$ | Hình cầu | Thùng | Tỉ lệ |
|---:|---:|---:|---:|---:|
| 4 | 1,57 | 4,93 | 16 | 30,8 % |
| 5 | 1,26 | 5,26 | 32 | 16,4 % |
| 6 | 1,05 | 5,17 | 64 | 8,1 % |
| 7 | 0,90 | 4,72 | 128 | 3,7 % |
| 8 | 0,79 | 4,06 | 256 | 1,6 % |
| 10 | 0,63 | 2,55 | 1024 | 0,25 % |
| 20 | 0,31 | 0,026 | 1 048 576 | 1 phần 41 triệu |

Oliver tính lại dòng mười chiều tới hai lần. Cậu đã chờ số mười một, vậy mà còn chưa được số ba.

![Hình 4. Thể tích của hình cầu bán kính 1, từ 1 đến 12 chiều. Lớn nhất là ở năm chiều.](figs/04-vi.svg)

Lý do nằm ở cột thứ hai. Chừng nào $n$ còn chưa quá $6$ thì $\frac{2\pi}n$ lớn hơn $1$, vì $2\pi$ vào khoảng $6{,}28$. Từ $n=7$ trở đi nó nhỏ hơn $1$. Vậy cho tới sáu chiều, hình cầu nào cũng lớn hơn hình cầu đứng trước nó hai bậc, còn từ bảy chiều thì nhỏ hơn. Lớn nhất chỉ có thể là năm hoặc sáu chiều, và bảng cho biết là năm: $5{,}26$ so với $5{,}17$. Từ $n=13$ trở đi, số ở cột thứ hai còn nhỏ hơn một nửa. Khi đó cứ thêm hai chiều là mất hơn một nửa phần còn lại, và dãy số đi về $0$.

Nhưng số năm này tùy vào đơn vị đo. Nó gắn với những cái hộp có cạnh bằng bán kính. Hãy lấy hộp có cạnh bằng nửa bán kính. Khi đó số hộp trong hình cầu $n$ chiều gấp $2^n$ lần, tức là $168$ với năm chiều, còn với sáu chiều đã là $331$. Nếu đếm bằng thùng thì được cột cuối, mà cột ấy giảm ngay từ đầu.

![Hình 5. Phần của thùng mà hình cầu lấp được, từ 1 đến 10 chiều.](figs/05-vi.svg)

## Nơi con mèo dọn đến ở

Cột thứ hai đã chứng tỏ tỉ lệ ấy giảm. Vậy phần trống nằm ở đâu? Hình cầu chạm vào mọi vách. Với $n$ chiều thì thùng có $2n$ vách, vách nào cũng cách tâm $1$. Góc thì khác. Ở mỗi góc, từng con số trong danh sách là $1$ hoặc $-1$, nên có $2^n$ góc, và bình phương khoảng cách tới tâm là $1+1+\dots+1=n$. Vậy góc nằm cách tâm $\sqrt n$. Với cái thùng trên bàn thì đó là $1{,}73$, và $8$ góc thì nhét rơm một lúc là đầy. Với mười chiều thì có $1024$ góc, góc nào cũng cách tâm $3{,}16$, mà hình cầu vẫn chỉ vươn tới $1$. Hình ảnh này giúp ta dễ hình dung, chứ chưa phải là chứng minh.

![Hình 6. Khoảng cách từ tâm tới vách và tới góc. Vách đứng yên một chỗ, còn góc thì lùi xa dần.](figs/06-vi.svg)

::: {.verse}
**Mèo Euclid và những cái góc**

| Quả cầu nằm gọn trong thùng,
| Mèo ngồi đếm tám góc chung quanh cầu.
| Góc nào cũng hẹp, cúi đầu,
| Co chân mới lọt, để râu thò ngoài.
|
| Đêm nằm mơ giấc mơ dài:
| Hơn nghìn góc trống, chẳng ai ngồi cùng.
| Mười chiều, thùng rộng mênh mông,
| Trăm phần, cầu lấp chưa xong một phần.
|
| Sáng ra đếm lại mấy lần:
| Vẫn là tám góc, co chân mới vừa.
| Mèo leo nắp gỗ nằm trưa,
| Mong mơ giấc cũ, lại thừa góc không.
:::

Chính hình cầu cũng đã khác đi. Hãy gọt nó như gọt cam, bỏ một lớp vỏ dày bằng $\frac1{20}$ bán kính. Phần còn lại là hình cầu bán kính $0{,}95$, nên thể tích của nó bằng $0{,}95^n$ lần cả quả. Với ba chiều, vỏ là $14$ phần trăm của quả. Với một trăm chiều, $0{,}95^{100}$ vào khoảng $0{,}006$, và vỏ là $99{,}4$ phần trăm.

![Hình 7. Bao nhiêu phần của hình cầu nằm trong lớp vỏ dày một phần hai mươi bán kính.](figs/07-vi.svg)

Hai bạn hỏi giáo sư Abel ai cần tới thứ quả như thế. Ông chỉ vào cuốn sổ của người đo băng. Mỗi sáng bác đọc mười cái cọc cắm trên băng và ghi lại từng cọc chênh bao nhiêu so với hôm trước. Đó là một danh sách mười con số. Theo quy định "số nào cũng nằm giữa $-1$ và $1$" thì mọi danh sách trong thùng đều được nhận. Theo quy định "tổng các bình phương không quá $1$" thì chỉ nhận những danh sách trong hình cầu. Với hai con số thì hai quy định thường cho cùng một câu trả lời. Với mười con số, nếu mọi danh sách trong thùng đều có khả năng như nhau, thì cứ $402$ danh sách qua được quy định thứ nhất mới có một qua được quy định thứ hai. Ai phải xét những danh sách dài thì nên biết mình đang dùng quy định nào, và đừng tin vào hình vẽ có hai chiều.

## Con đường đã đi

![Hình 8. Từ cái que trong thùng tới hình cầu nhiều chiều, gần như chỉ có vỏ.](figs/08-vi.svg)

Người đo băng bế mèo Euclid ra khỏi góc thùng, nhét rơm vào đó rồi đóng nắp. Bác đếm tám đồng bỏ vào phong bì. Alice nhìn ra đống tuyết cạnh cửa. Hình cầu thì gửi được, vì tới lớp vỏ là hết. Đống tuyết thì dường như chẳng hết ở đâu cả. Nó cao ở giữa, thấp dần về mọi phía, và đến một chỗ nào đó người ta thôi không gọi nó là đống nữa. Một vật cứ mỏng dần, mỏng dần mà không hề có mép thì chứa được bao nhiêu?

## Bí mật toán học

> **Hình cầu.** Hình cầu bán kính $1$ trong không gian $n$ chiều gồm mọi danh sách số thực $(x_1;\dots;x_n)$ có $x_1^2+\dots+x_n^2\le1$. Gọi $\omega_n$ là thể tích của nó. Khi đó $\omega_1=2$, $\omega_2=\pi$, và với mọi $n\ge3$
>
> $$\omega_n=\frac{2\pi}n\,\omega_{n-2}$$
>
> **Các giá trị.** Chúng tăng cho tới $\omega_5=\frac{8\pi^2}{15}\approx5{,}26$, sau đó giảm, và tiến tới $0$.
>
> **Bán kính khác.** Hình cầu bán kính $R$ có thể tích $\omega_nR^n$. Vì thế phần ngoài của nó, nằm giữa hai bán kính $(1-e)R$ và $R$ với $0<e<1$, chiếm tỉ lệ $1-(1-e)^n$, và khi $n$ lớn thì đó là gần như tất cả.
>
> **Cái hộp.** Cái hộp cạnh $2$ vừa khít ngoài hình cầu bán kính $1$ có thể tích $2^n$, và các góc của nó cách tâm $\sqrt n$.

Cách đọc các ký hiệu: $n$ là số chiều, còn $x_1$ đến $x_n$ là các con số của danh sách, trong truyện là $a,b,c,d$. Chữ Hy Lạp $\omega$ đọc là ômêga, và $\omega_n$ là con số đã gọi là $B_n$. Chữ $e$ ở đây là bề dày của lớp vỏ, tính theo phần của bán kính. Trong truyện nó là $\frac1{20}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hình cầu là một điều kiện cho danh sách | Danh sách $(a;b;c;d)$ | Tính được ở nơi không ai vẽ nổi |
| Dựng hình cầu từ một hình tròn | Các que trên sàn của quả cầu | Từ $n-2$ chiều lên $n$ chiều |
| Hệ số $2\pi/n$ | Dãy cột lên rồi xuống | Lớn hơn 1 cho tới $n=6$ |
| Những cái góc | Mèo Euclid trong đám rơm | Thùng phần lớn là trống |
| Lớp vỏ | Quả cam toàn vỏ | Khi có nhiều chiều, gần như mọi danh sách của hình cầu nằm sát mép |

## Thử nghĩ xem

1. Một danh sách có mười con số, số nào cũng là $\frac13$. Nó có nằm trong hình cầu bán kính $1$ không? Nếu số nào cũng là $\frac14$ thì sao?
2. Cô em gái muốn một quả cầu có bán kính gấp đôi. Nó bằng bao nhiêu hộp cỡ cũ, và bưu điện thu bao nhiêu cho cái thùng của nó?
3. Trong hình cầu mười chiều, bao nhiêu phần nằm gần tâm hơn nửa bán kính?

::: {.answers}
**Lời giải.** 1. Mười lần $\frac19$ là $\frac{10}9$, lớn hơn $1$, nên danh sách đầu nằm ngoài. Mười lần $\frac1{16}$ là $\frac58$, nên danh sách sau nằm trong. Cả hai lần, từng con số riêng ra trông đều nhỏ. 2. Kéo giãn $2$ lần theo ba chiều thì thể tích tăng $2^3=8$ lần, nên quả cầu bằng $8\cdot4{,}19\approx33{,}5$ hộp. Thùng rộng $4$, và bưu điện thu $64$ đồng. 3. Hình cầu bên trong có bán kính $\frac12$, nên tỉ lệ là $(\frac12)^{10}=\frac1{1024}$. Thế là chưa tới một phần mười của một phần trăm.
:::

## Ghi chú lịch sử

**Cuốn sách bị từ chối hai lần.** Ludwig Schläfli dạy học ở Thun mười năm. Ông biết nhiều thứ tiếng, nên năm 1843 Steiner, Jacobi và Dirichlet đưa ông đi cùng tới Roma để phiên dịch. Từ năm 1850 đến năm 1852 ông viết một công trình dài về thứ hình học có $n$ chiều, trong đó một nhóm giá trị xác định một điểm, còn mặt phẳng và không gian chỉ là các trường hợp $2$ và $3$. Viện Hàn lâm Khoa học Áo từ chối nó, rồi viện hàn lâm ở Berlin cũng từ chối. Vài phần được in trong các tạp chí. Toàn bộ công trình ra mắt năm 1901, khi ông đã mất.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Ludwig Schläfli", MacTutor.*
