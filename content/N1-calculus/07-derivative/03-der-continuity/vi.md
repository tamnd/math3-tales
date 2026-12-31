---
title: Cú giật của bánh xe
form: 2
quote: "Có ai đẩy đâu. Đang đứng yên thì cả bọn bỗng vội."
by: "Mười một chiếc đĩa, khai chung một lời"
---

Đếm đến mười thì mười một chiếc đĩa rơi khỏi kệ bếp. Chiếc thứ mười hai ở lại, mang một vết nứt chạy từ bên này sang bên kia. Trước đó, không khí trang nghiêm lắm. Bánh xe mới đã treo đúng chỗ, máng còn khô, và nửa làng đứng trên bờ, tay giữ mũ. Bà thợ xay kéo cửa nước lên, Alice đếm từng giây, và nước chảy xuống mười mét máng. Đến mười thì nước tới bánh xe, rồi đến lượt mấy chiếc đĩa.

Bà thợ xay quét mảnh vỡ. Bánh xe treo ở phía bên kia bức tường, đâu có chạm vào chiếc đĩa nào. Nhưng kệ đóng vào chính bức tường ấy, và bức tường đã lãnh một cú giật. Trước tiếng mười, tốc độ của bánh xe là $0$. Sau tiếng mười, tốc độ là $2$ mét trên giây. *Còn đúng lúc mười thì sao?*

## Một bánh xe, hai câu trả lời

Alice đã chấm một vạch đỏ trên vành bánh xe. Sau $t$ giây, vạch đỏ đi được bao xa? Cho đến thời điểm $10$: chưa đi đâu cả. Từ đó mỗi giây đi $2$ mét, nên sau $t$ giây là $2\,(t-10)$ mét. Thật ra lúc khởi động có mất vài phần trăm giây, nhưng mắt thường không thấy, và ta bỏ qua. Rồi ta làm như đã làm với nút bấc ở Chương 7.1: lấy quãng đường chia cho thời gian, với những khoảng thời gian ngày càng ngắn ở hai phía của thời điểm ấy.

| Thời gian $h$ | Trung bình từ $10-h$ đến $10$ | Trung bình từ $10$ đến $10+h$ |
|---|---:|---:|
| 1 giây | 0 | 2 |
| 1 phần mười | 0 | 2 |
| 1 phần trăm | 0 | 2 |
| 1 phần nghìn | 0 | 2 |

![Hình 1. Quãng đường của vạch đỏ. Đến thời điểm 10, đồ thị nằm ngang, sau đó có độ dốc 2. Chỗ nối là một điểm gãy.](figs/01-vi.svg)

Cột nào cũng giữ nguyên một con số, nhưng hai cột không khớp nhau. Đạo hàm đòi một con số chung cho cả hai bên. Ở đây chỉ có hai **đạo hàm một phía**: **đạo hàm trái** là $0$ và **đạo hàm phải** là $2$. Tại thời điểm $10$, bánh xe không có tốc độ. Bánh xe thì vẫn nguyên vẹn, nhưng đồ thị thì gãy: ở đó có một **điểm gãy**.

Oliver thì thích hòa giải. Một bên bảo $0$, một bên bảo $2$, thế thì lấy khoảng giữa là $1$. Nhưng ở Chương 7.2, sai số của đường thẳng đem chia cho $h$ phải tiến về $0$. Đường thẳng có độ dốc $1$ thì sao? Sau tiếng mười $h$ giây, đường này sai $h$ mét, và trước tiếng mười $h$ giây cũng sai đúng chừng ấy. Đem chia cho $h$ thì được tròn $1$, ở cả hai bên, dù nhìn gần đến đâu. Bánh xe đã đơn giản hóa của ta có tốc độ $0$ trước tiếng mười, $2$ sau tiếng mười, và không lúc nào là $1$.

::: {.verse}
**Chiếc đĩa thứ mười hai**

| Mười hai chiếc đĩa một hàng,
| Đến mười, mười một vội vàng bước ra.
| Chiếc còn ở lại kêu ca:
| "Trước mười đứng lặng, sau đà lên hai.
| Đúng mười là mấy? Hỏi hoài,
| Cả chồng mảnh vỡ chưa ai trả lời."
:::

## Con mèo bỗng ở chỗ khác

Trong bếp lúc ấy còn có một con mèo. Khi tiếng mười vang lên, chú mèo đen Euclid nằm trên ghế dài, cách sàn nửa mét. Thoắt một cái, chú đã ở trên nóc tủ, cách sàn hai mét rưỡi. Bà thợ xay thề rằng ở giữa chẳng có gì cả. Mèo bằng xương bằng thịt thì phải mất một lúc mới lên được đó, nhưng ta cứ tin bà và thử tính xem.

| Thời gian $h$ sau tiếng mười | Độ cao tăng thêm | Trung bình |
|---|---:|---:|
| 1 giây | 2 m | 2 |
| 1 phần mười | 2 m | 20 |
| 1 phần trăm | 2 m | 200 |
| 1 phần nghìn | 2 m | 2000 |

![Hình 2. Độ cao của con mèo, theo lời bà thợ xay. Hai đường thẳng ứng với một giây và một phần mười giây. Điểm thứ hai càng gần thì đường thẳng qua hai điểm càng dốc.](figs/02-vi.svg)

Những tốc độ trung bình này chẳng tiến tới con số nào cả. Độ cao tăng thêm vẫn là hai mét, thời gian thì ngắn dần, nên bạn nêu số nào tỉ sai phân cũng sẽ vượt qua số ấy. Ở Chương 5, ta gọi hàm số là **liên tục** tại điểm $a$ nếu khi $h\to0$, giá trị $f(a+h)$ tiến tới $f(a)$. Bước nhảy phá vỡ điều kiện ấy. Còn những cách phá dữ dội hơn, nhưng với ta một con mèo là đủ.

Biết đâu có hàm số nào không liên tục tại một điểm mà vẫn có đạo hàm ở đó? Không có đâu, và chỉ một dòng là đủ thấy. Lấy $h$ khác $0$ bất kỳ. Độ thay đổi bằng tỉ sai phân nhân với bước đi:

$$f(a+h)-f(a)=\frac{f(a+h)-f(a)}h\cdot h.$$

Hãy xem trước với nút bấc. Với những bước không quá một giây, các tốc độ trung bình của nút bấc tại thời điểm $10$ nằm giữa $1{,}9$ và $2{,}1$. Trong một phần trăm giây, nút bấc không thể đi xa hơn $2{,}1\cdot\frac1{100}$ mét, chừng hai xentimét, và trong một phần nghìn giây không quá chừng hai milimét. Thời gian càng ngắn thì nút bấc càng ở gần chỗ cũ.

Với hàm số nào có đạo hàm tại $a$ cũng vậy. Thừa số thứ nhất tiến tới con số $f'(a)$, thừa số thứ hai tiến về $0$, nên tích tiến về $f'(a)\cdot0=0$. Độ thay đổi tan mất, và điều đó nói rằng $f$ liên tục tại $a$. **Hàm số có đạo hàm tại đâu thì liên tục tại đó.** Nói gọn: có tốc độ thì không nhảy.

Định lý này có ích vì đỡ tốn công. Ngày 1 tháng 1, tiền tem cho một lá thư gửi bác thợ tăng lên, hôm trước giá cũ, hôm sau giá mới. Đúng nửa đêm thì giá tăng nhanh bao nhiêu? Khỏi phải chia gì hết. Giá đã nhảy thì không có câu trả lời.

## Câu này không đọc ngược được

Oliver học thuộc lòng câu ấy, và vì câu ngắn nên cậu học luôn cả chiều ngược lại. Cậu bảo: không nhảy thì có tốc độ. Nhưng vạch đỏ có nhảy đâu. Đúng lúc mười, vạch đỏ ở mét thứ $0$, và ngay sau đó vẫn còn rất gần $0$. Đồ thị của bánh xe liên tục, thế mà tại điểm gãy lại không có đạo hàm. Chiều ngược lại sai.

Điểm gãy chưa phải phản ví dụ duy nhất. Vết nứt trên chiếc đĩa thứ mười hai cho thấy một cách khác. Lấy tâm đĩa làm $0$ thì vết nứt chạy như đồ thị của căn bậc ba $\sqrt[3]x$, tức là số mà lũy thừa bậc ba bằng $x$. Đường này không nhảy. Nhưng ở gần $0$ thì dốc ghê gớm. Tỉ sai phân tại $0$ là $\frac{\sqrt[3]h}h$:

| $h$ | $1$ | $\frac18$ | $\frac1{1000}$ | $\frac1{1000000}$ |
|---|---:|---:|---:|---:|
| $\sqrt[3]h$ | $1$ | $\frac12$ | $\frac1{10}$ | $\frac1{100}$ |
| Tỉ sai phân | 1 | 4 | 100 | 10000 |

![Hình 3. Vết nứt trên chiếc đĩa thứ mười hai. Các đường thẳng kẻ từ tâm ngày càng dốc, tiến gần đường thẳng đứng bao nhiêu cũng được.](figs/03-vi.svg)

Lần này các đường thẳng qua $0$ có tiến dần tới một đường, nhưng đường ấy dựng đứng, gọi là **tiếp tuyến thẳng đứng**. Nhưng đường thẳng đứng thì không có độ dốc. Độ dốc là "sang phải chừng này thì lên bao nhiêu", mà ở đây chẳng có gì sang phải. Đạo hàm phải là một con số, mà ở đây độ dốc vượt quá mọi con số.

## Con mọt giữa hai thanh gỗ

Cách thứ ba do con mọt ở Chương 7.2 tìm ra. Trên bàn có hai thanh gỗ đóng đinh chéo nhau ở giữa, trông như cái kéo mở, và khoảng giữa hai thanh phủ đầy bột. Con mọt đi từ bên phải vào, để lại một vệt chân. Nhưng từ khi bánh xe chạy, cái bàn cứ rung nhè nhẹ, thành ra mọt ta loạng choạng hết va thanh này lại va thanh kia. Ta tính vị trí kể từ cái đinh. Tại $1$, mọt chạm thanh trên, tại $\frac12$ chạm thanh dưới, tại $\frac14$ lại chạm thanh trên, và cứ thế, mỗi lần khoảng cách tới cái đinh giảm một nửa. Mọt thật thì chẳng mấy chốc sẽ quá to so với khe, nhưng ta hãy hình dung một đường không bao giờ dừng. Bên trái cái đinh, đường ấy cũng đi như thế, chỉ lộn ngược lại.

Hai thanh gỗ có độ dốc $1$ và $-1$, nên ở vị trí $x$, đường ấy cách mức nằm ngang nhiều nhất là $|x|$. Tới cái đinh thì khe khép kín, nên không có bước nhảy nào. Nhưng độ dốc tại đó là bao nhiêu? Hãy kẻ đường thẳng từ cái đinh đến con mọt. Tại $1$, độ dốc là $1$, tại $\frac12$ là $-1$, tại $\frac14$ lại là $1$. Các độ dốc ấy không tiến tới con số nào, dù chỉ xét một phía.

![Hình 4. Bên trái, vệt chân đi từ thanh này sang thanh kia, tỉ sai phân vẫn là 1 và −1. Bên phải, vệt chân đi giữa hai đường cong chạm nhau ở cái đinh, và tỉ sai phân tiến về 0.](figs/04-vi.svg)

Phải chăng đường rung thì không thể có độ dốc? Hãy uốn hai thanh gỗ cho có độ cao $x^2$ và $-x^2$, chạm nhau ở cái đinh. Vệt chân vẫn lên xuống không dứt.

| Vị trí $h$ của con mọt | $1$ | $\frac12$ | $\frac14$ | $\frac18$ |
|---|---:|---:|---:|---:|
| Tỉ sai phân giữa hai thanh gỗ | $1$ | $-1$ | $1$ | $-1$ |
| Tỉ sai phân giữa hai đường cong | $1$ | $-\frac12$ | $\frac14$ | $-\frac18$ |

Giờ thì vệt chân cách mức nằm ngang nhiều nhất là $h^2$, nên ở cả hai bên cái đinh, tỉ sai phân có độ lớn nhiều nhất là $\frac{h^2}{|h|}=|h|$, và số này tiến về $0$. Đạo hàm tại cái đinh tồn tại và bằng $0$. Rung cũng chẳng sao, miễn là tắt đủ nhanh, nhanh hơn $h$. Ta gọi đó là **rung tắt dần**.

Hỏng tại một điểm, ba điểm, một trăm điểm: có phải những điểm như thế lúc nào cũng hiếm? Ai cũng muốn tin như vậy. Nhưng có những đường không nhảy ở đâu cả mà *chẳng điểm nào* có đạo hàm. Soi dưới tấm kính nào chúng cũng lởm chởm y như cũ. Ở đây ta tạm tin điều ấy, và đến Chương 14 sẽ tự dựng một đường như thế.

## Phải nhìn vào đúng điểm ấy

Còn một cái bẫy nữa nằm ngay trong công thức. Cho $f(x)=x^2$ với mọi $x$ khác $0$, còn $f(0)=1$, vì có người đã nhấc riêng điểm này lên. Ở bên cạnh $0$, đạo hàm là $2x$, và số này tiến về $0$. Thế có phải $f'(0)=0$ không? Không, vì tại $0$ có một bước nhảy từ $1$ xuống sát $0$. Công thức $2x$ chỉ đúng ở bên cạnh số $0$. Tại điểm nào có chuyện khác thường thì phải quay về với tỉ sai phân.

Bây giờ cũng giải thích được chuyện mấy chiếc đĩa. Thật ra đồ thị lúc bánh xe khởi động không gãy hẳn, vì việc ấy mất vài phần trăm giây. Nhưng muốn đưa một bánh xe nặng lên đủ tốc độ trong khoảng thời gian ngắn như thế thì phải có một cú đẩy rất mạnh, và bức tường phải chịu cú đẩy ấy. Người lái xe nhả côn từ từ, hay cái thang máy khởi động êm, là đang uốn cong điểm gãy này cho êm.

## Con đường đã đi

![Hình 5. Ai ở phòng nào. Hàm số nào có đạo hàm cũng không nhảy, nhưng không nhảy thì chưa chắc có đạo hàm.](figs/05-vi.svg)

![Hình 6. Từ mấy chiếc đĩa đến cái bẫy công thức.](figs/06-vi.svg)

::: {.verse}
**Những chỗ không có tốc độ**

| Con mèo nhảy một phát,
| Độ dốc chẳng còn đâu.
| Bánh xe có hai số,
| Hai bên chẳng khớp nhau.
|
| Có đạo hàm, không nhảy:
| Câu ấy đúng mười mươi.
| Đem đọc ngược thì hỏng,
| Bánh xe đứng ra cười.
:::

Từ đó, mỗi lần mở cửa nước bà thợ xay chỉ nhích lên từng ngón tay một, và những chiếc đĩa mới mua cứ nằm yên trên kệ. Bánh xe quay, kéo theo hai bánh nhỏ hơn, và hai bánh ấy kéo theo cối đá. Cả cối xay giờ toàn những thứ thay đổi vì một thứ khác thay đổi. Tốc độ của từng phần thì Alice tính được. Nhưng làm sao từ đó biết tốc độ của cả bộ máy, mà không phải bắt đầu lại với những khoảng thời gian ngày càng ngắn?

## Bí mật toán học

> **Định lý.** Nếu $f$ khả vi tại $a$ thì $f$ liên tục tại $a$.
>
> **Chiều ngược lại sai.** Các hàm số sau liên tục tại $0$ mà không có đạo hàm tại đó:
> $|x|$ (điểm gãy), $\sqrt[3]x$ (tiếp tuyến thẳng đứng), $x\sin\frac1x$ với giá trị $0$ tại $0$ (đường rung).
>
> **Đạo hàm một phía.** $f'_+(a)=\lim\limits_{h\to0^+}\frac{f(a+h)-f(a)}h$, còn $f'_-(a)$ cũng như thế với $h\to0^-$. Tại một điểm trong, $f$ khả vi khi và chỉ khi cả hai tồn tại và bằng nhau.
>
> **Rung tắt dần.** Nếu $|f(a+h)-f(a)|\le c\,h^2$ với mọi $h$ nhỏ, trong đó $c$ là hằng số, thì $f'(a)=0$.

Ký hiệu $h\to0^+$ nghĩa là $h$ dương và tiến về $0$, tức là chỉ nhìn sang phải. Khi một số lớn dần, sin của số ấy cứ lên xuống giữa $-1$ và $1$ như sóng, hết lượt này đến lượt khác. Khi $x$ tiến gần $0$ thì $\frac1x$ lớn lên mãi, nên $\sin\frac1x$ lên xuống không dứt. Nhân với $x$, giá trị chỉ còn nằm giữa $x$ và $-x$, như vệt chân giữa hai thanh gỗ. Với $x^2\sin\frac1x$ thì hai thanh gỗ đã uốn cong, và đạo hàm tại $0$ bằng $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Có đạo hàm thì không nhảy | Trong chốc lát nút bấc vẫn ở gần chỗ cũ | Kiểm tra nhanh: đã nhảy thì không có đạo hàm |
| Điểm gãy | Bánh xe khi đếm đến mười | Hai độ dốc, mỗi bên một con số |
| Tiếp tuyến thẳng đứng | Vết nứt trên chiếc đĩa thứ mười hai | Dốc hơn mọi số |
| Đường rung | Con mọt giữa hai thanh gỗ | Không có giới hạn, dù chỉ xét một phía |
| Rung tắt dần | Con mọt giữa hai đường cong | Rung mà tắt đủ nhanh thì vẫn có đạo hàm |

## Thử nghĩ xem

1. Cho $f(x)=|x^2-4|$. Hai đạo hàm một phía tại $2$ là bao nhiêu? Ở đó có đạo hàm không?
2. Có người nối $x^2$ với $x\le1$ vào $2x-1$ với $x>1$. Đường này có nhảy tại $1$ không? Ở đó có đạo hàm không?
3. Bà thợ xay nói: "Đúng trưa, cân của tôi nhảy từ ba kilôgam lên năm, và đúng lúc ấy lượng bột tăng bảy kilôgam mỗi giây." Câu này sai ở đâu?

::: {.answers}
**Lời giải.** 1. Bên phải $2$, ta có $f(2+h)=4h+h^2$, và tỉ sai phân $4+h$ tiến tới $4$. Bên trái $2$, với $h<0$, ta có $f(2+h)=-(4h+h^2)$, và tỉ sai phân tiến tới $-4$. Ở đó có điểm gãy, không có đạo hàm. 2. Tại $1$, cả hai công thức đều cho $1$, nên không có bước nhảy. Từ bên trái, tỉ sai phân là $2+h$ và tiến tới $2$. Từ bên phải, tỉ sai phân luôn bằng $2$. Vậy đạo hàm tồn tại và bằng $2$: đoạn thẳng nối vào chính là tiếp tuyến. 3. Chỗ nào có bước nhảy thì không có đạo hàm. Sau trưa, các tốc độ trung bình của cái cân lớn vượt mọi số, nên số bảy không thể là giới hạn của chúng.
:::

## Ghi chú lịch sử

**Đường không thẳng ở đâu cả.** Năm 1872, Karl Weierstrass tìm ra một hàm số liên tục mà không có đạo hàm tại bất kỳ điểm nào. Một số người làm giải tích thấy khó chịu. Từ năm 1861, Riemann đã gợi ý rằng có thể tìm được một hàm số như vậy, nhưng ví dụ của ông vẫn có đạo hàm ở một số điểm. MacTutor viết rằng chính sự chặt chẽ mà Weierstrass luôn coi trọng đã dẫn ông tới hàm số này, còn những người khó chịu là những người quen dựa vào trực giác. Ở đây có vẽ hình cũng chẳng giúp được trực giác: nét bút chì trông trơn tru ở giữa hai đỉnh nhọn, còn đồ thị của hàm số này lại có thêm đỉnh ở đó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Karl Weierstrass", MacTutor.*

**Tập giấy nằm ở Praha.** Bernard Bolzano ở Praha cũng có một hàm số liên tục ở mọi nơi mà không khả vi ở đâu cả. Nhưng phần lớn công trình của ông vẫn nằm ở dạng bản thảo, và nhiều bài phải đến năm 1862 hoặc muộn hơn mới được in. Ông đã mất năm 1848. MacTutor nói rằng vì thế chúng không ảnh hưởng đến sự phát triển của ngành này. Hai công trình đã được in, năm 1816 và 1817, có một mục đích khác: Bolzano muốn phép tính vi tích phân không còn cần đến những số vô cùng bé. Định lý trong câu chuyện này cũng không cần đến chúng. Trong đó chỉ có một tỉ số, một phép nhân và một giới hạn.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Bernard Bolzano", MacTutor.*
