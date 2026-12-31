---
title: Hai chiếc mũ, một tấm bản đồ
form: 2
quote: "Tôi đã đọc thư của ông, và tôi nhận ra nét chữ."
by: "Ông giữ sổ, gửi ông giữ sổ"
---

Cứ thứ hai ông giữ sổ viết cho mình một lá thư, và cứ thứ ba ông lại giận vì lá thư ấy. Với tư cách trưởng phòng phía đông, ông viết cho trưởng phòng phía tây, chọn loại giấy đẹp nhất và ký tên với đầy đủ chức vụ. Chuyện là về tấm bản đồ con sông trên tường hành lang. Phòng phía đông làm cho bản đồ rộng ra, bằng cách dán thêm giấy vào bên phải. Phòng phía tây làm cho bản đồ cao lên, bằng cách dán thêm giấy vào phía trên. Hai phòng đã làm việc cật lực suốt hai tuần, và giờ phòng nào cũng đòi trả công phần của mình.

Trong thư viết rằng phòng phía đông đã dán thêm sáu mét vuông. Thư trả lời viết rằng phòng phía tây đã dán thêm sáu mét vuông. Oliver với lấy cuộn thước dây treo trên đinh. Cả tấm bản đồ chỉ lớn thêm tám.

Một hình chữ nhật lớn lên ở hai phía cùng lúc thì phía nào góp bao nhiêu?

## Sáu với sáu là tám

Lúc đầu bản đồ rộng 1 mét, cao 1 mét. Sau hai tuần, nó rộng 3 mét, cao 3 mét. Vậy từ 1 mét vuông nó đã thành 9 mét vuông.

Trưởng phòng phía đông tính thế này: tôi làm cho bản đồ rộng thêm 2 mét, mà nó cao 3 mét, vậy $2\cdot3=6$ là của tôi. Trưởng phòng phía tây làm cho bản đồ cao thêm 2 mét, mà nó rộng 3 mét, nên ông này cũng ra 6. Phép tính nào cũng đúng. Nhưng hình vuông ở góc trên bên phải, 2 mét nhân 2 mét, có mặt trong cả hai phép tính. Và $6+6-4=8$.

![Hình 1. Tấm bản đồ sau hai tuần. Hình vuông ở góc trên bên phải thì phòng nào cũng nhận.](figs/01-vi.svg)

"Vậy mỗi bên một nửa góc ấy," ông giữ sổ nói, rồi đội một chiếc mũ lên xem chiếc mũ ấy có đồng ý không. Chia thế thì công bằng, nếu hai phòng làm nhanh như nhau. Đằng này lại không. Thế là Alice hỏi: lúc nào đã dán cái gì?

Tại thời điểm $t$, tính bằng tuần, bề rộng là $u(t)=1+t$. Mỗi tuần nó tăng 1 mét. Chiều cao là $v(t)=1+\frac{t^2}2$. Lúc đầu nó tăng chậm, về cuối tăng nhanh. Một dải dán bên phải cao bằng chiều cao của bản đồ *vào lúc ấy*. Một dải dán phía trên rộng bằng bề rộng của bản đồ vào lúc ấy.

Trước hết, giả sử mỗi phòng chỉ dán mỗi tuần một lần, và phòng phía đông dán trước. Tuần đầu, phòng này dán một dải rộng 1, cao 1. Sau đó phòng phía tây dán một dải cao 0,5, rộng 2. Tuần sau, dải bên phải rộng 1, cao 1,5, còn dải phía trên cao 1,5, rộng 3.

![Hình 2. Mỗi tuần dán một lần, bên phải dán trước. Các dải bên phải có 2,5 mét vuông, các dải phía trên có 5,5.](figs/02-vi.svg)

Cộng cả lại là 8. Nhưng nếu lần nào phía trên cũng dán trước thì dải bên phải cao hơn, 1,5 rồi 3, và phòng phía đông được 4,5 chứ không phải 2,5. Hai mét vuông chênh nhau ấy là những góc mà dải bên phải gặp dải phía trên. Ai dán sau thì được góc.

| Bao lâu dán một lần | Bên phải, nếu dán trước | Bên phải, nếu dán sau | Góc tranh chấp |
|---|---:|---:|---:|
| Mỗi tuần một lần | 2,5 | 4,5 | 2 |
| Mỗi ngày một lần | 3,194 | 3,480 | 0,286 |
| Mỗi giờ một lần | 3,327 | 3,339 | 0,012 |

Dán càng nhiều lần thì các góc càng nhỏ. Mỗi góc rộng bằng một bước của bề rộng và cao bằng một bước của chiều cao, mà bước nào cũng ngắn lại. Nếu mỗi tuần dán $n$ lần thì có $2n$ góc, mỗi góc rộng $\frac1n$, còn chiều cao của chúng cộng lại là 2 mét. Vậy tất cả các góc gộp lại có $\frac2n$ mét vuông. Rốt cuộc chẳng còn gì để tranh nhau.

::: {.verse}
**Thư qua thư lại**

| "Thưa ông, tấm bản đồ
| Thêm tám mét vuông rồi.
| Sáu mét vuông tôi dán."
| Ông kia: "Sáu là tôi!"
|
| Góc hai nhân hai ấy
| Ông nào cũng tính vào.
| Dán từng dải thật mỏng,
| Góc ấy còn là bao.
:::

## Chia cho công bằng

Vậy ta cho cả hai phòng dán liên tục không nghỉ. Trong một quãng ngắn $h$, bề rộng tăng chừng $u'(t)\cdot h$, và dải bên phải cao $v(t)$. Gộp mọi dải như thế lại thì được một tích phân, mà ở đây $u'(t)=1$:

$$\int_0^2v(t)\,u'(t)\,dt=\int_0^2\Bigl(1+\frac{t^2}2\Bigr)dt=2+\frac86=\frac{10}3$$

Ở phía trên, chiều cao tăng $v'(t)=t$ mét mỗi tuần, và dải rộng $u(t)$:

$$\int_0^2u(t)\,v'(t)\,dt=\int_0^2(1+t)\,t\,dt=2+\frac83=\frac{14}3$$

Cả hai tích phân đều tính theo truyện trước, mỗi cái một phép trừ. Tổng là $\frac{24}3=8$, đúng như phải thế.

![Hình 3. Dán liên tục không nghỉ. Góc của bản đồ đi dọc theo đường cong sẫm màu. Phần dưới đường cong là giấy dán bên phải, phần trên đường cong là giấy dán phía trên.](figs/03-vi.svg)

Quy tắc đứng sau chuyện này gọi là **tích phân từng phần**:

$$\int_a^bv\,u'\,dt+\int_a^bu\,v'\,dt=u(b)\,v(b)-u(a)\,v(a)$$

Các dải bên phải và các dải phía trên gộp lại bằng hình chữ nhật cuối trừ hình chữ nhật đầu. Ta còn thấy được điều này mà không cần giấy với hồ dán. Quy tắc đạo hàm của tích ở Chương 7 nói rằng $u\cdot v$ có độ dốc $u'v+uv'$. Vậy $u\cdot v$ là một nguyên hàm của tổng ấy, phần còn lại đã có truyện 11.3 lo. Lý do thứ hai này dùng được cả cho những hàm số đi xuống hoặc nằm dưới 0. Khi đó các dải bị bóc ra, hoặc được tính với dấu trừ.

## Đổi việc cho nhau

Nếu ta không phải là tấm bản đồ thì quy tắc này để làm gì? Hãy coi nó như một bản hợp đồng. Hai tích phân có tổng chỉ tốn một phép trừ. Biết một cái thì có luôn cái kia. Vậy ta được phép đưa đi một tích phân khó và nhận về một tích phân dễ hơn.

Oliver tìm một cái khó: $\int_0^1x(1-x)^4\,dx$. Cậu bắt đầu nhân ra, và chẳng thích thú gì. Alice thì đọc hàm số dưới dấu tích phân thành $u\cdot v'$. Cô chọn $u$ là $x$, vì độ dốc của nó chỉ là 1. Còn $v'$ là $(1-x)^4$, và đó là độ dốc của $v=-\frac{(1-x)^5}5$. Ở đây hình chữ nhật cuối và hình chữ nhật đầu đều bằng 0, vì $v(1)=0$ và $u(0)=0$. Do đó hai tích phân cộng lại bằng 0, và

$$\int_0^1x(1-x)^4\,dx=\int_0^1\frac{(1-x)^5}5\,dx=\frac1{5\cdot6}=\frac1{30}$$

Chữ $x$ đứng trước đã biến mất, chỉ còn một lũy thừa. Trong lúc đó Oliver cũng nhân xong: $\frac12-\frac43+\frac64-\frac45+\frac16$, và kết quả cũng là $\frac1{30}$.

![Hình 4. Cuộc đổi việc. Phần đất dưới đường cong bên trái và phần đất dưới đường cong bên phải bằng nhau, mỗi phần một phần ba mươi. Phần bên phải dễ tính hơn.](figs/04-vi.svg)

| Tích phân từ 0 đến 1 | Nhân ra | Đổi việc |
|---|---|---|
| $x(1-x)^4$ | 5 số hạng, hệ số lớn nhất là 6 | $\frac1{5\cdot6}=\frac1{30}$ |
| $x(1-x)^{40}$ | 41 số hạng, hệ số lớn nhất là 137 846 528 820 | $\frac1{41\cdot42}=\frac1{1722}$ |

Nhưng cũng có hợp đồng lỗ. Nếu chọn $u=(1-x)^4$ và $v'=x$ thì thứ nhận về là $\int_0^12x^2(1-x)^3\,dx$. Đẳng thức vẫn đúng, chỉ là tệ hơn trước, vì lũy thừa của $x$ đứng trước đã tăng lên. Trước khi ký, hãy tự hỏi: lấy đạo hàm thì $u$ có đơn giản đi không? Và ta có biết hàm số nào có đạo hàm là $v'$ không?

## Một dải dán trong chớp mắt

Một buổi tối, trưởng phòng phía đông mất kiên nhẫn. Ông mua một dải làm sẵn, rộng 2 mét, rồi dán lên một phát, đúng lúc hết tuần đầu. Lần ấy bản đồ cao $1+t$ mét. Nó vẫn lớn từ $1\cdot1$ thành $3\cdot3$, tức là thêm 8. Các dải phía trên rộng 1 trong tuần đầu và rộng 3 trong tuần sau, nên có $1+3=4$ mét vuông. Với bên phải, quy tắc hỏi đến độ dốc của bề rộng. Trước bước nhảy nó bằng 0, sau bước nhảy nó cũng bằng 0, nên tích phân cho 0. Nhưng $4+0$ đâu phải là 8.

Thiếu mất cái dải làm sẵn, rộng 2 mét, cao 2 mét. Dải ấy được dán mà không tốn chút thời gian nào, mà việc gì không tốn thời gian thì tích phân không thấy, như số 25 của Oliver ở truyện 11.2 đã cho ta biết. Quy tắc cần bề rộng và chiều cao có độ dốc ở mọi thời điểm. Nếu một trong hai nhảy bậc thì phải tự tay cộng thêm bước nhảy.

![Hình 5. Hết tuần đầu, bề rộng nhảy từ 1 lên 3. Mảnh màu xám, 2 nhân 2, không nằm trong tích phân nào.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Sự lớn lên của một tích rẽ thành hai tích phân, rồi gặp lại nhau trong một phép trừ. Từ đó một nhánh dẫn đến cuộc đổi việc, nhánh kia dẫn đến trường hợp quy tắc không dùng được.](figs/06-vi.svg)

::: {.verse}
**Bản hợp đồng**

| Việc tôi tính mãi chưa ra,
| Việc ông một loáng thế là xong đây.
| Cuối trừ đầu, biết tổng này,
| Thì ta đổi việc, làm ngay cho rồi.
| Đổi xong mà khó gấp đôi
| Thì xin đổi lại, ai ngồi ghế ai.
:::

Thứ tư, ông giữ sổ không viết thư. Ông viết một tờ biên nhận. Phòng phía đông được $\frac{10}3$ mét vuông, phòng phía tây được $\frac{14}3$, còn cái góc thì không ai được, vì không có góc nào cả. Ông ký bên trái, đổi mũ, đọc lại từ đầu với vẻ nghi ngờ, rồi ký bên phải. Xong ông tự bắt tay mình.

Để mừng hòa bình, phòng phía tây sẽ có tiệc trà, từ ba giờ đến bốn giờ. Đồng hồ treo tường điểm ba giờ thì ông đặt ấm lên bếp. Đồng hồ điểm bốn giờ, và nước chỉ vừa mới bắt đầu sôi. Sao trà chưa kịp pha mà một giờ đã hết?

## Bí mật toán học

> **Tích phân từng phần.** Cho $u$ và $v$ khả vi trên đoạn $[a,b]$, với $u'$ và $v'$ khả tích trên đoạn ấy. Khi đó $\displaystyle\int_a^bu(t)\,v'(t)\,dt=\bigl[u(t)\,v(t)\bigr]_a^b-\int_a^bu'(t)\,v(t)\,dt$.

Cách đọc các ký hiệu: $\bigl[u(t)v(t)\bigr]_a^b$ là $u(b)v(b)-u(a)v(a)$. Dấu trừ đứng trước tích phân mà ta nhận về trong cuộc đổi việc.

Vì sao điều này đúng: theo quy tắc đạo hàm của tích, $u\cdot v$ khả vi và có đạo hàm $u'v+uv'$. Các hàm số $u$ và $v$ liên tục nên khả tích, mà tích và tổng của các hàm số khả tích thì khả tích. Điều sau cùng này ta lấy từ Chương 10. Vậy phần thứ hai của định lý cơ bản dùng được cho $u\cdot v$: tích phân của $u'v+uv'$ bằng $u(b)v(b)-u(a)v(a)$. Tích phân của một tổng bằng tổng các tích phân, và ta chuyển một trong hai sang vế kia.

Bức tranh với tấm bản đồ đòi hỏi nhiều hơn: $u$ và $v$ phải tăng. Chứng minh thì không cần điều đó.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai tích phân, một hình chữ nhật | Tấm bản đồ với các dải bên phải và phía trên | Viết ra được quy tắc mà không cần giở sách |
| Các góc biến mất | Dán theo tuần, theo ngày, theo giờ | Hiểu vì sao không có gì bị tính hai lần |
| Đổi việc | Bản hợp đồng với chính mình | Biến $x(1-x)^{40}$ thành một lũy thừa |
| Chọn $u$ để nó đơn giản đi | Độ dốc của $x$ là 1 | Biết nên đưa cái gì đi |
| Không được nhảy bậc | Dải làm sẵn dán trong chớp mắt | Biết lúc nào bị thiếu một mảnh |

## Thử nghĩ xem

1. Tính $\int_0^1x(1-x)^3\,dx$ bằng cách đổi việc.
2. Tính $\int_1^2x(x-1)^5\,dx$. Cẩn thận, có một trong hai hình chữ nhật khác 0.
3. Cho $u$ và $v$ bằng 0 tại $a$ và tại $b$. Khi đó $\int_a^bu\,v'\,dt+\int_a^bu'\,v\,dt$ bằng bao nhiêu? Điều này có nghĩa gì với một tấm bản đồ lúc đầu và lúc cuối đều không có tờ giấy nào?

::: {.answers}
**Lời giải.** 1. Chọn $u=x$ và $v=-\frac{(1-x)^4}4$. Cả hai hình chữ nhật đều bằng 0, và còn lại $\int_0^1\frac{(1-x)^4}4\,dx=\frac1{4\cdot5}=\frac1{20}$. 2. Chọn $u=x$ và $v=\frac{(x-1)^6}6$. Hai hình chữ nhật cho $\frac26-0=\frac13$. Từ đó trừ đi $\int_1^2\frac{(x-1)^6}6\,dx=\frac1{42}$. Kết quả là $\frac{14}{42}-\frac1{42}=\frac{13}{42}$. 3. Tổng bằng 0. Bao nhiêu giấy đã dán vào, bên phải hay phía trên, cuối cùng đều bị bóc ra hết.
:::

## Ghi chú lịch sử

**Một quy tắc từ cuốn sách về các bước.** Người ta ghi công tìm ra tích phân từng phần cho Brook Taylor, một người Anh có tên gắn với một loại chuỗi nổi tiếng. Cuốn *Methodus incrementorum directa et inversa* của ông ra đời năm 1715. Cũng trong cuốn ấy, ông mở ra phép tính sai phân hữu hạn, tức là phép tính với những bước dài cố định, giống như một phòng mỗi tuần dán một lần. Những năm ấy Taylor làm thư ký của Hội Hoàng gia ở London.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Brook Taylor", MacTutor History of Mathematics, Đại học St Andrews.*

**Quy tắc đạo hàm của tích trong một bản thảo.** Quy tắc này nằm trong bản thảo mà Gottfried Wilhelm Leibniz viết ở Paris ngày 21 tháng 11 năm 1675. Cũng trong bản thảo ấy, ông lần đầu dùng cách viết $\int f(x)\,dx$. Năm 1684 ông cho in các quy tắc cho lũy thừa, tích và thương. Bài báo ấy không có chứng minh nào, và Jacob Bernoulli gọi nó là một câu đố chứ không phải một lời giải thích.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gottfried Wilhelm von Leibniz", MacTutor History of Mathematics, Đại học St Andrews.*
