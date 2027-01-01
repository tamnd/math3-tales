---
title: Lông chim giữa những mũi tên
form: 2
quote: "Tôi sinh ra để nằm dưới một cái tai. Chẳng ai dặn trước là sẽ lên cao thế này."
by: "Một chiếc lông, đang bay qua chong chóng thứ ba"
---

Người đọc chong chóng gió đem gối ra phơi, và treo luôn lên một chiếc chong chóng, vì quanh đó chẳng có gì khác để treo. Với mỗi chiếc gối, người ta chỉ dại như thế được một lần. Chong chóng xoay, đường chỉ bục ra, và từng chiếc lông chim thò đầu ra ngắm cảnh.

Bác sống trên một sườn núi trống, phía trên những thửa ruộng cuối cùng. Ở đó có bốn mươi chín chiếc chong chóng gió đứng thành bảy hàng thẳng, chiếc nọ cách chiếc kia một trăm mét. Sáng nào bác cũng đi hết lượt, chong chóng chỉ hướng nào, gió mạnh đến đâu, bác ghi hết vào sổ. Cô bé Alice và cậu Oliver lên đây để xem việc ấy, nhưng thứ hai bạn thấy đầu tiên lại là một chiếc gối đang xẹp dần.

Oliver cầm cái vỏ gối, hứa sẽ đem lông về. Chiếc chong chóng treo gối chỉ về hướng bắc, nên cậu chạy về hướng bắc, hai trăm mét trong một phút. Tới nơi, cậu vừa thở vừa giăng miệng vỏ gối ra chờ. Chờ mãi mà không có lấy một chiếc lông.

Khi mỗi chỗ có một ngọn gió riêng, chiếc lông sẽ bay về đâu?

## Mỗi chỗ một mũi tên

Giữa sườn núi có một cây cột. Lấy cột làm mốc, bác đọc chong chóng đếm theo từng trăm mét: $x$ là về đông, $y$ là về bắc. Cột ở $(0;\ 0)$, còn chiếc gối treo ở $(2;\ 0)$, cách cột hai trăm mét về phía đông.

Gió ở mỗi chiếc chong chóng, bác cũng ghi bằng hai số, một số cho hướng đông, một số cho hướng bắc. Hai số ấy cho biết sau một phút gió đưa một vật nhẹ đi mấy trăm mét, nếu dọc đường vật ấy chỉ gặp đúng ngọn gió đó. Đây là một phần trang sổ sáng hôm ấy.

| Chỗ | Gió ở đó | Nói thành lời |
|---|---|---|
| $(1;\ 0)$ | $(0;\ 1)$ | mỗi phút 100 mét về bắc |
| $(2;\ 0)$ | $(0;\ 2)$ | 200 mét về bắc |
| $(2;\ 1)$ | $(-1;\ 2)$ | 100 mét về tây và 200 mét về bắc |
| $(0;\ 2)$ | $(-2;\ 0)$ | 200 mét về tây |
| $(-2;\ 0)$ | $(0;\ -2)$ | 200 mét về nam |
| $(0;\ 0)$ | $(0;\ 0)$ | lặng gió |

![Hình 1. Sáu chỗ trong bảng. Mũi tên bắt đầu ở đúng chỗ của nó, và kết thúc ở nơi vật nhẹ sẽ tới sau một phút, nếu dọc đường chỉ gặp đúng ngọn gió ấy.](figs/01-vi.svg)

Alice đọc trang sổ hai lần thì thấy quy luật: hai số chỉ chỗ đứng đổi chỗ cho nhau, rồi số đứng trước đổi dấu. Tại $(x;\ y)$ gió là $(-y;\ x)$. Nhờ quy luật ấy, những chỗ nằm giữa các chong chóng cũng có mũi tên.

Một quy tắc như thế gọi là **trường vector**: mỗi chỗ trong một vùng ứng với một mũi tên. Chữ "trường" ở đây không phải trường học, mà gần với chữ "trường" trong "quảng trường", chỉ cả một khoảng rộng. Ta viết $F$ cho cả trường, và $F(x;\ y)=(-y;\ x)$ cho mũi tên tại $(x;\ y)$. Ở chân cột, mũi tên là $(0;\ 0)$. Đó cũng là một mũi tên, tuy hơi khó vẽ.

Nếu vẽ cả bốn mươi chín mũi tên đúng độ dài thật, chúng sẽ nằm chồng lên nhau như que diêm đổ ra bàn. Vì vậy trên bản đồ, mũi tên nào cũng được vẽ bằng một phần tư độ dài thật. Mọi mũi tên cùng thu nhỏ như nhau, nên nhìn vẫn biết chỗ nào gió mạnh gấp đôi chỗ nào.

![Hình 2. Cả bản đồ gió sáng hôm ấy. Mũi tên nào cũng vẽ bằng một phần tư độ dài thật. Càng xa cột gió càng mạnh.](figs/02-vi.svg)

## Lông bay đi đâu

Oliver đã tin vào mũi tên ở $(2;\ 0)$. Mũi tên ấy không sai, nhưng chỉ đúng tại chỗ. Một thoáng sau, chiếc lông đã nhích lên phía bắc, và ở chỗ mới gió thổi hơi chếch về tây. Chỗ tiếp theo, gió chếch thêm chút nữa. Khi Oliver đứng ở $(2;\ 2)$, chiếc lông đầu tiên đang ở cách cậu gần một trăm mét và cứ thế bay xa về bên trái.

Hãy đứng ở cột mà nhìn chiếc lông. Hướng nhìn là mũi tên $(x;\ y)$, còn gió ở đó là $(-y;\ x)$. Tích vô hướng của hai mũi tên là

$$x\cdot(-y)+y\cdot x=0,$$

mà tích bằng $0$ nghĩa là vuông góc (Chương 1). Vậy gió không đẩy chiếc lông ra xa cột, cũng không kéo về gần cột. Có thể kiểm tra bằng bình phương khoảng cách, $x^2+y^2$. Số này thay đổi với tốc độ $2x\cdot x'+2y\cdot y'$, trong đó dấu phẩy trên đọc là "thay đổi nhanh chừng nào". Chiếc lông nghe theo gió nên $x'=-y$ và $y'=x$, và tốc độ ấy là $-2xy+2xy=0$. Khoảng cách giữ nguyên, còn chiếc lông bay thành vòng tròn.

![Hình 3. Oliver chạy thẳng theo mũi tên đầu tiên. Chiếc lông thì đến chỗ nào gặp mũi tên chỗ ấy, nên bay vòng quanh cột. Các mũi tên xanh được vẽ ngắn hơn độ dài thật.](figs/03-vi.svg)

Bay hết một vòng mất bao lâu? Ở khoảng cách 2, mũi tên dài 2, còn đường tròn dài $2\pi\cdot2$. Vậy một vòng mất $2\pi$ phút, khoảng $6{,}28$ phút. Chiếc lông ở khoảng cách 1 bay chậm bằng một nửa, nhưng đường cũng ngắn bằng một nửa. Trên sườn núi sáng hôm ấy, lông ở gần hay ở xa cũng bay hết một vòng trong chừng ấy thời gian.

Nhờ sin và cosin, ta nói được sau $t$ phút chiếc lông ở đâu. Cosin và sin của $t$ là hai tọa độ của một điểm xuất phát từ phía đông và đi một quãng dài $t$ trên đường tròn bán kính 1. Ở đây đường tròn lớn gấp đôi:

$$\mathbf r(t)=(2\cos t;\ 2\sin t),\qquad \mathbf r'(t)=(-2\sin t;\ 2\cos t).$$

Cặp số thứ hai là vận tốc của chiếc lông. So với cặp thứ nhất, hai số đã đổi chỗ, và số đứng trước đã đổi dấu. Nghĩa là lúc nào vận tốc cũng đúng bằng mũi tên tại chỗ chiếc lông đang bay.

| Phút | Chỗ của chiếc lông | Vận tốc, cũng là gió tại chỗ |
|---:|---|---|
| 0 | $(2;\ 0)$ | $(0;\ 2)$ |
| 1 | $(1{,}08;\ 1{,}68)$ | $(-1{,}68;\ 1{,}08)$ |
| 2 | $(-0{,}83;\ 1{,}82)$ | $(-1{,}82;\ -0{,}83)$ |
| 3 | $(-1{,}98;\ 0{,}28)$ | $(-0{,}28;\ -1{,}98)$ |
| $2\pi$ | $(2;\ 0)$ | $(0;\ 2)$ |

Một đường đi như vậy gọi là **đường dòng** của trường: tại mỗi thời điểm, vận tốc bằng đúng mũi tên của trường ở chỗ đang đứng. Viết bằng ký hiệu thì $\mathbf r'(t)=F(\mathbf r(t))$.

Trong lúc ấy Alice đã ngồi xuống bãi cỏ cạnh chiếc chong chóng ở $(2;\ 0)$. Hơn sáu phút sau, chiếc lông đầu tiên bay tới từ phía nam, những chiếc khác nối theo, đúng thứ tự lúc ra đi. Cô chỉ việc cầm hai góc tạp dề mà hứng.

::: {.verse}
**Gửi người cầm vỏ gối**

| Lông bay, chớ chạy theo sau,
| Mũi tên một chỗ, biết đâu muôn phương.
| Mỗi nơi mỗi gió chủ trương,
| Lông nghe từng chỗ, vẽ đường thành cong.
| Nếu mà khép lại một vòng
| Thì ngồi mà đợi, chớ hòng đuổi theo.
:::

## Ba buổi sáng khác

Bác đọc chong chóng mừng vì có lại chiếc gối. Còn đường chỉ bục thì bác không vui. Alice xin xem trang sổ của vài buổi sáng khác, trước khi có ai lại treo gối lên chong chóng.

Trang thứ nhất, chỗ nào gió cũng là $(1;\ \frac12)$. Với ngọn gió này thì Oliver nghĩ đúng: chiếc lông cứ bay thẳng mãi.

Trang thứ hai, gió tại $(x;\ y)$ là $(x;\ y)$, tức là chính hướng nhìn từ cột. Chiếc lông bay thẳng ra xa cột, và khoảng cách đang là bao nhiêu thì tăng nhanh bấy nhiêu. Theo N1, một số như vậy tăng như $e^t$, mỗi phút gấp $e\approx2{,}72$ lần. Sau $2\pi$ phút, khi ngọn gió quay tròn đã đưa lông về tới nơi, thì ngọn gió này đưa chiếc lông từ 200 mét ra tận chừng 107 kilômét, nếu ở xa đến thế gió vẫn thổi theo quy tắc cũ.

Trang thứ ba, gió là $(x;\ -y)$. Chiếc lông vừa bay xa về phía đông vừa sà từ phía bắc xuống. Hãy thả một chiếc ở $(\frac12;\ 2)$. Sau khoảng $0{,}69$ phút, số thứ nhất tăng gấp đôi, vì $e^{0{,}69}$ gần bằng 2, và cũng trong thời gian ấy số thứ hai giảm một nửa.

| Phút | $x$ | $y$ | $x\cdot y$ |
|---:|---:|---:|---:|
| 0 | $\frac12$ | 2 | 1 |
| 0,69 | 1 | 1 | 1 |
| 1,39 | 2 | $\frac12$ | 1 |

Tích hai số không đổi, và không chỉ ở ba lúc ấy. Tốc độ thay đổi của tích là $x'y+xy'$, mà $x'=x$ và $y'=-y$, nên tốc độ ấy là $xy-xy=0$. Chiếc lông bay dọc theo đường cong $xy=1$, một đường hypebol. Cứ hình dung hình chữ nhật có một góc ở cột và góc đối diện ở chiếc lông: hình ấy dài ra và thấp xuống, còn diện tích vẫn là 1.

![Hình 4. Ba buổi sáng khác, với vài đường dòng. Chấm tròn là chỗ thả lông. Trái: gió đều. Giữa: gió thổi thẳng ra xa. Phải: đường cong có x nhân y bằng 1, và hai hình chữ nhật diện tích 1.](figs/04-vi.svg)

"Thôi, từ nay tôi phơi gối trong nhà," bác đọc chong chóng nói.

## Hỏi được bản đồ những gì

Oliver bây giờ rất nể tấm bản đồ và hỏi đủ thứ. Nhưng bản đồ không biết hết mọi chuyện.

| Câu hỏi | Trả lời |
|---|---|
| Chỗ nào cũng có một đường dòng đi qua ư? | Có, đúng một đường, nếu $P$ và $Q$ trong $F=(P;\ Q)$ có các đạo hàm riêng liên tục. |
| Đi theo được bao lâu? | Chắc chắn là được một lúc, còn đi mãi thì bản đồ không hứa. |
| Nhìn nét vẽ có biết giờ không? | Không. Với gió $(-2y;\ 2x)$, chiếc lông vẫn bay trên vòng tròn cũ, nhưng chỉ mất $3{,}14$ phút. |
| Nếu đang đi mà gió đổi thì sao? | Khi ấy bản đồ này không đủ. Nó chỉ có một mũi tên cho mỗi chỗ, và không có đồng hồ. |

Hai câu trả lời đầu, ta tạm tin mà chưa chứng minh. Lý do thì thấy được một phần: nếu hai đường dòng cắt nhau, một mũi tên sẽ phải đưa cùng một chiếc lông đi hai hướng. Nhưng hai đường cũng có thể chỉ chạm nhẹ vào nhau rồi tách ra, và muốn loại trừ chuyện đó thì cần một định lý về phương trình vi phân. Đó là định lý Picard và Lindelöf, và phần chứng minh thì phải tìm trong sách về phương trình vi phân.

Trường vector không phải lúc nào cũng là gió. Ở Chương 4, mỗi chỗ trên núi có một **gradient**: mũi tên $\nabla f$ chỉ hướng lên dốc nhất và vuông góc với đường mức. Vậy ngọn núi $f$ trơn nào cũng cho ta một trường. Chiếc bát tròn có độ cao $\frac12(x^2+y^2)$ dốc $x$ về phía đông và $y$ về phía bắc, và các mũi tên của nó chính là trang sổ thứ hai. Trang thứ ba thuộc về mặt yên ngựa $\frac12(x^2-y^2)$. Chiếc lông nào đi theo những mũi tên như thế thì chỉ có lên, vì ở mọi chỗ mà mũi tên khác vector 0, mũi tên đều chỉ lên dốc.

![Hình 5. Hai quả đồi nhìn từ trên xuống. Nét mảnh là đường mức, mũi tên là gradient. Ở đâu mũi tên cũng vuông góc với đường mức.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ một chiếc chong chóng đến cả chặng bay của chiếc lông.](figs/06-vi.svg)

Buổi tối, bác đọc chong chóng đếm lại lông, thấy thiếu một chiếc. Alice tìm ra nó ngay dưới chân cột. Từ sáng nó đã rơi xuống đúng chỗ có mũi tên $(0;\ 0)$, và cả ngày chẳng nhúc nhích.

::: {.verse}
**Bốn buổi sáng**

| Sáng đầu tiên, gió lượn,
| Lông về đúng chỗ treo.
| Sáng thứ hai, gió thẳng,
| Lông đi thẳng một lèo.
|
| Sáng thứ ba, gió tỏa,
| Lông xa cột, xa dần.
| Sáng thứ tư, một số
| Chẳng đổi, cứ đem nhân.
:::

Chiếc lông thì gió đưa đâu đi đó. Con người có giày, có ý riêng, muốn cắt ngang ngọn gió theo hướng nào cũng được. Lúc thì gió đẩy sau lưng, lúc thì gió chắn trước mặt. Vậy trên cả quãng đường, gió cho người đi bộ được bao nhiêu?

## Bí mật toán học

> **Trường vector.** Một trường vector trên miền $D$ của $\mathbb R^n$ là một ánh xạ $F:D\to\mathbb R^n$. Trong mặt phẳng, $F(x;\ y)=(P(x;\ y);\ Q(x;\ y))$.
>
> **Đường dòng.** Đường $\mathbf r(t)$ trong $D$ là một đường dòng của $F$ nếu $\mathbf r'(t)=F(\mathbf r(t))$ với mọi thời điểm $t$ của nó.
>
> **Qua mỗi điểm một đường.** Nếu các đạo hàm riêng của $F$ tồn tại và liên tục, và $D$ là tập mở, thì qua mỗi điểm của $D$ có đúng một đường dòng, ít nhất là trong một khoảng thời gian ngắn.
>
> **Trường gradient.** Nếu $F=\nabla f$ thì các mũi tên vuông góc với đường mức của $f$. Dọc theo một đường dòng, độ cao không bao giờ giảm: $\frac{d}{dt}f(\mathbf r(t))=\lVert\nabla f(\mathbf r(t))\rVert^2\ge0$.

Ký hiệu $\mathbb R^n$ chỉ tất cả các bộ $n$ số, còn $F:D\to\mathbb R^n$ nghĩa là từ mỗi chỗ trong $D$, $F$ làm ra một mũi tên. Một miền là tập mở nếu quanh mỗi điểm của miền, hướng nào cũng còn một chút chỗ trống. Hai gạch $\lVert\cdot\rVert$ chỉ độ dài mũi tên. Dòng cuối suy từ quy tắc đạo hàm của hàm hợp (Chương 5): độ cao của người đi đường thay đổi với tốc độ $\nabla f\cdot\mathbf r'$, mà ở đây $\mathbf r'$ chính là $\nabla f$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trường vector | Bốn mươi chín chong chóng, mỗi chiếc một mũi tên | Mô tả gió, sức nặng hay độ dốc ở mọi chỗ cùng lúc |
| Một tỉ lệ cho mọi mũi tên | Bản đồ vẽ thu còn một phần tư | So được chỗ mạnh với chỗ yếu |
| Đường dòng | Chiếc lông đến đâu hỏi gió ở đó | Theo dõi một vật trôi |
| Gió $(-y;\ x)$ | Mũi tên vuông góc với hướng nhìn từ cột | Biết chiếc lông sẽ quay về |
| Gió $(x;\ -y)$ | Hình chữ nhật dài ra và thấp xuống | Tìm thứ không đổi dọc đường |
| Trường gradient | Mũi tên vuông góc với đường mức | Xem ngọn núi như một ngọn gió thổi lên dốc |

## Thử nghĩ xem

1. Với gió $(y;\ 0)$, chiếc lông thả ở $(0;\ 1)$ bay đi đâu? Chiếc thả ở $(0;\ -1)$ thì sao, và chiếc thả ở $(0;\ 0)$?
2. Vào buổi sáng có gió $(-y;\ x)$, bác đọc chong chóng thả một chiếc lông ở khoảng cách 1 và một chiếc ở khoảng cách 3, cả hai đều ở phía đông cột. Sau $\pi$ phút hai chiếc ở đâu?
3. Mọi mũi tên trên bản đồ ngắn đi một nửa. Các đường dòng thay đổi thế nào, và thời gian thay đổi thế nào?

::: {.answers}
**Lời giải.** 1. Trên đường bay, $y$ không đổi, nên chiếc thứ nhất bay thẳng về đông với tốc độ 1, chiếc thứ hai bay thẳng về tây. Chiếc thứ ba nằm yên, cũng như mọi chiếc lông trên đường $y=0$. 2. Sau $\pi$ phút, mỗi chiếc đi được nửa vòng. Chúng ở $(-1;\ 0)$ và $(-3;\ 0)$, cả hai đều đúng hướng tây. 3. Các đường trên bản đồ vẫn như cũ, vì mọi hướng vẫn như cũ. Nhưng quãng nào cũng mất thời gian gấp đôi.
:::

## Ghi chú lịch sử

**Tấm bản đồ gió.** Năm 1686, Edmond Halley, người mà tên nay được đặt cho một ngôi sao chổi, công bố một bản đồ thế giới ghi những ngọn gió thường thổi trên các đại dương. Đó là bản đồ thời tiết đầu tiên được in ra. Lúc ấy ông là biên tập viên tờ tạp chí của Hội Hoàng gia Anh. Mười hai năm sau, ông tự mình ra biển. Chuyến thứ nhất phải quay về sớm vì lục đục với thủy thủ. Chuyến thứ hai, từ 1699 đến 1700, đưa ông đi dọc các bờ Đại Tây Dương, rồi ông công bố những bản đồ về kim la bàn, trong đó có những đường nối các chỗ mà kim lệch khỏi hướng bắc một góc như nhau. Trên cả hai loại bản đồ, mỗi chỗ trên biển có một hướng riêng, như sườn núi với những chiếc chong chóng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Edmond Halley", MacTutor.*
