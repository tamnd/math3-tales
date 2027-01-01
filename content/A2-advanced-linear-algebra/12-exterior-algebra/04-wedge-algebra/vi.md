---
title: Gói kiện này vào kiện kia
form: 2
quote: "Dây buộc đã đến nơi nguyên vẹn. Xin vui lòng gửi nốt kiện hàng."
by: "Một khách hàng của phòng bưu kiện"
---

Hôm thứ Năm, Oliver buộc bác gác kho vào cái bàn, và lần này là để làm toán hẳn hoi. Mỗi sợi chỉ là một cạnh của kiện hàng, và cậu đang đếm xem các sợi chỉ cắt nhau mấy lần. Lúc đầu cậu chỉ cần sáu chiếc đinh ghim và ba sợi chỉ. Rồi cậu muốn có nhiều hơn, mà áo khoác của bác thì có tới chín chiếc cúc.

Mọi chuyện bắt đầu từ hai tờ đơn đặt hàng. Tờ thứ nhất đặt cạnh $2$, theo sau là tấm $13$. Tờ thứ hai đặt tấm $13$, theo sau là cạnh $2$. Từ hôm thứ Hai, trên tường của bác gác kho có một quy tắc: gọi ngược, dấu liền đổi. Thế là kiện thứ nhất bác ghi dấu cộng, kiện thứ hai bác ghi dấu trừ, rồi cộng lại. Tổng bằng $0$. Vậy là cả hai khách đều chẳng nhận được gì, và bác đã ngồi viết thư báo tin buồn cho họ.

Oliver thấy chuyện này đáng buồn nhưng đúng luật. Cậu bảo hai thứ đổi chỗ thì đổi dấu, mà ở đây một cạnh và một tấm vừa đổi chỗ cho nhau. Alice ngắm hai tờ đơn rất lâu. Đây là hai kiện khác nhau, hay chỉ là một kiện được viết hai lần?

![Hình 1. Hai tờ đơn trên bàn, và bác gác kho giữa mấy sợi chỉ. Chưa ai biết giữa hai tờ đơn là dấu gì.](figs/01-vi.svg)

## Kiện hàng là một dãy cạnh

Trước hết phải nói rõ ghép hai kiện hàng nghĩa là gì. Ta viết các cạnh của kiện thứ nhất, rồi viết tiếp các cạnh của kiện thứ hai, và lấy tích ngoài của tất cả.

$$(v_1\wedge\cdots\wedge v_k)\wedge(w_1\wedge\cdots\wedge w_l)=v_1\wedge\cdots\wedge v_k\wedge w_1\wedge\cdots\wedge w_l$$

Đó là **tích ngoài** của hai kiện hàng. Kiện có $k$ cạnh ghép với kiện có $l$ cạnh thì được kiện có $k+l$ cạnh. Nếu là tổng của nhiều kiện thì tách tổng ra, như đã làm với từng cạnh. Dấu ngoặc không quan trọng: với ba kiện, buộc hai kiện đầu trước hay hai kiện sau trước thì cuối cùng vẫn là ngần ấy cạnh đứng thành một dãy như nhau.

Nhưng cùng một tấm có thể viết bằng nhiều cặp cạnh. Ví dụ, $e_1\wedge(e_3+e_1)$ vẫn là tấm $e_1\wedge e_3$, vì $e_1\wedge e_1=0$. Vậy tích có phụ thuộc vào cặp cạnh đã chọn không? Ta đặt $e_2$ lên trước:

$$e_2\wedge e_1\wedge(e_3+e_1)=e_2\wedge e_1\wedge e_3+e_2\wedge e_1\wedge e_1=e_2\wedge e_1\wedge e_3$$

Chẳng có gì thay đổi, và lúc nào cũng thế. Hãy giữ nguyên kiện thứ nhất. Khi đó dãy dài là một quy tắc nhận các cạnh của kiện thứ hai. Nó công bằng với từng cạnh, và cho $0$ khi có hai cạnh bằng nhau. Từ thứ Ba ta đã biết quy tắc như thế chỉ cần đến nhãn. Với các cạnh của kiện thứ nhất, lý do cũng y như vậy.

Vậy tờ thứ nhất viết $e_2\wedge e_1\wedge e_3$, tờ thứ hai viết $e_1\wedge e_3\wedge e_2$. Đó là hai thứ tự của cùng ba cạnh, mà từ thứ Hai ta đã biết mỗi thứ tự đáng giá bao nhiêu. Cứ đổi chỗ hai cạnh đứng cạnh nhau thì đổi dấu một lần. Chỉ còn việc đếm số lần đổi chỗ.

## Những sợi chỉ cắt nhau

Alice đếm bằng đinh ghim. Cô cắm ba chiếc xuống bàn theo thứ tự của tờ thứ nhất, $2,1,3$. Phía dưới, cô cắm ba chiếc nữa theo thứ tự của tờ thứ hai, $1,3,2$. Rồi cô căng sợi chỉ nối $1$ với $1$, $2$ với $2$, $3$ với $3$. Sợi chỉ của cạnh $2$ cắt cả hai sợi kia. Mỗi chỗ cắt là một lần đổi chỗ hai cạnh đứng cạnh nhau, vậy có hai lần đổi chỗ. Dấu đổi hai lần nên vẫn như cũ.

$$e_2\wedge(e_1\wedge e_3)=(e_1\wedge e_3)\wedge e_2$$

![Hình 2. Những sợi chỉ của hai tờ đơn. Cạnh phải đi qua cả hai cạnh của tấm, nên có hai chỗ cắt.](figs/02-vi.svg)

Vậy hai khách đặt cùng một kiện. Quy tắc của Oliver đúng với hai cạnh đơn lẻ, vì chỉ có một chỗ cắt. Còn một cạnh đi qua một tấm là đi qua hai cạnh, và lần sau gỡ lại việc của lần trước. Một cạnh và một tấm đổi chỗ cho nhau mà chẳng mất gì.

Mới có một trường hợp thì Oliver chưa chịu tin, và đó là lúc cậu cần đến mấy chiếc cúc áo. Nếu kiện có $k$ cạnh đổi chỗ với kiện có $l$ cạnh thì mỗi sợi chỉ của kiện này cắt mỗi sợi chỉ của kiện kia đúng một lần. Có $k\cdot l$ chỗ cắt, và dấu là $(-1)^{kl}$.

| Đổi chỗ | Số chỗ cắt | Dấu |
|---|---:|:---:|
| cạnh và cạnh | $1\cdot1=1$ | − |
| cạnh và tấm | $1\cdot2=2$ | + |
| tấm và tấm | $2\cdot2=4$ | + |
| cạnh và hộp | $1\cdot3=3$ | − |
| tấm và hộp | $2\cdot3=6$ | + |
| hộp và hộp | $3\cdot3=9$ | − |

Bác gác kho chính là hàng cuối cùng trong bảng. Phải mất chín chỗ cắt, hai vòng quanh bàn và một chiếc chân ghế mới xong. Dấu chỉ đổi khi cả hai số đều lẻ. Một tấm có hai cạnh, nên nó đi qua thứ gì cũng không làm đổi dấu.

![Hình 3. Tấm đi qua tấm, và hộp đi qua hộp. Đếm các chỗ cắt: bốn, và chín.](figs/03-vi.svg)

::: {.verse}
**Sợi chỉ của Oliver**

| Mỗi lần hai sợi cắt nhau,
| Dấu đang là cộng, phút sau đã trừ.
| Qua hai sợi, dấu y như
| Lúc chưa căng sợi, bác ừ: hiểu ngay.
| Ba qua ba, chín chỗ này,
| Chín là số lẻ, dấu xoay thành âm.
| Bác ngồi, sợi quấn, lầm rầm:
| Việc này tôi đã nghĩ thầm từ lâu.
:::

Những sợi chỉ còn giúp một việc nữa. Trên cái kệ hôm thứ Ba, số của các cạnh phải xếp tăng dần. Ta viết gọn $e_2\wedge e_4$ thành $e_{24}$, các tấm khác cũng thế. Vậy $e_{24}\wedge e_{13}$ là gì? Trong dãy $2,4,1,3$, có ba lần số lớn đứng trước số nhỏ: $2$ trước $1$, $4$ trước $1$, và $4$ trước $3$. Khi xếp lại, đúng những cặp ấy phải cắt nhau. Vậy $e_{24}\wedge e_{13}=-e_{1234}$. Còn kiện của hai tờ đơn sáng nay thì vào ngăn $123$ với dấu trừ: tờ thứ nhất có $2$ đứng trước $1$, tờ thứ hai có $3$ đứng trước $2$. Nếu hai kiện có chung một cạnh thì khỏi phải xếp. Cạnh ấy có mặt hai lần, và tích bằng $0$.

## Một kiện ghép với chính nó

Nếu đem một kiện ghép với một kiện y hệt thì sao? Với một cạnh thì được $0$, đó là điều mong muốn hôm thứ Hai. Với một pha trộn $\alpha$ bất kỳ của những kiện có số cạnh lẻ, các chỗ cắt cho câu trả lời. Khi $\alpha$ và $\alpha$ đổi chỗ, dấu phải đổi, mà nhìn vào thì chẳng thấy gì khác. Vậy $\alpha\wedge\alpha=-\alpha\wedge\alpha$, hai lần tích ấy bằng $0$, nên tích bằng $0$. (Trên chiếc đồng hồ hai giờ, nơi $1+1=0$, không được phép làm bước cuối này. Ở đó tích vẫn bằng $0$, nhưng phải xem từng mảnh. Một loại gặp chính nó thì trùng cạnh nên cho $0$, còn hai loại khác nhau thì gặp nhau hai lần, với hai dấu ngược nhau.)

Với các tấm thì lý lẽ này không dùng được, vì dấu của chúng không đổi. Một tấm đơn lẻ $u\wedge v$ ghép với chính nó thì vẫn được $0$, vì cạnh nào cũng có mặt hai lần. Nhưng hãy lấy tổng của hai tấm không có cạnh chung, $\omega=e_{12}+e_{34}$. Có bốn mảnh:

| $\wedge$ | $e_{12}$ | $e_{34}$ |
|---|---|---|
| $e_{12}$ | $0$ | $e_{1234}$ |
| $e_{34}$ | $e_{34}\wedge e_{12}=e_{1234}$ | $0$ |

$$\omega\wedge\omega=2\,e_{1234}$$

Khi $1+1$ khác $0$ thì kết quả này khác $0$, nên $\omega$ không thể là một tấm đơn lẻ, tìm cạnh kiểu gì cũng vô ích. (Trên chiếc đồng hồ hai giờ, bình phương ấy bằng $0$ và chẳng nói lên điều gì. Phép thử ngày mai thì ở đó vẫn dùng được.) Bác gác kho đang để một tổng như thế ở ngăn đề chữ *Tấm*. Alice viết thêm một dấu hỏi vào sau chữ ấy.

## Cả kho là một đại số

Cho đến giờ, mỗi ngăn là một không gian riêng, tấm chỉ cộng với tấm. Nay phép nhân dẫn từ ngăn này sang ngăn khác, nên gom tất cả vào một chỗ thì tiện hơn. Trong không gian ba chiều, cả kho có $1+3+3+1=8$ loại, và vector của nó là pha trộn của mọi loại, ví dụ $2+e_1-3e_{12}$. Trông như thể đem một con số cộng với một cái que và một tấm thảm. Nhưng thật ra đó chỉ là một bản kê có tám chỗ, mà đi chợ thì có ai thắc mắc vì sao trứng với nến lại nằm chung một tờ giấy đâu.

Không gian này cùng với phép nhân ấy là **đại số ngoài** $\Lambda V$. Gọi là một đại số vì đó là một không gian trong đó còn nhân được, và phép nhân công bằng với cả hai phía. Kiện không có cạnh, tức là số $1$, nhân vào đâu cũng không làm thay đổi gì. Với $n$ cạnh thì số chiều là $2^n$, vì mỗi cạnh hoặc đi hoặc ở.

![Hình 4. Toàn bộ bảng nhân với ba cạnh. Màu xám là 0. Màu cam là chỗ dấu bị đổi.](figs/04-vi.svg)

Nhìn bảng sẽ thấy kiện nhiều cạnh nhân với kiện nhiều cạnh thì phần lớn là $0$, vì không đủ cạnh mà chia. Khi tổng số cạnh lớn hơn $n$ thì tích luôn bằng $0$.

## Nhân một lần là biết

Phép nhân này để làm gì? Buổi chiều có một thùng gỗ chuyển đến, trong có ba thanh, và tờ đơn ghi *Một chiếc hộp*. Ba thanh là $(1,1,0)$, $(0,1,1)$ và $(1,0,-1)$. Chúng dựng được thành hộp, hay cùng nằm bẹp trong một mặt phẳng? Có thể đi tìm một tổ hợp tuyến tính bằng $0$. Nhưng cũng có thể ghép cả ba lại rồi xem kết quả.

Hai thanh đầu cho $e_{12}+e_{13}+e_{23}$, theo quy tắc trong bìa sổ áp dụng cho từng cặp cột. Thanh thứ ba là $e_1-e_3$. Đứng sau tấm kia, $e_1$ chỉ ghép được với $e_{23}$, phải đi qua hai cạnh, nên được $+e_{123}$. Mảnh $-e_3$ chỉ ghép được với $e_{12}$, đã đứng đúng chỗ, nên được $-e_{123}$. Cộng lại bằng $0$. Ba thanh nằm bẹp, không có hộp nào cả. (Thật ra thanh thứ ba bằng thanh thứ nhất trừ thanh thứ hai.)

Hôm thứ Hai ta đã thấy các cạnh phụ thuộc thì cho $0$. Nhưng nếu tích bằng $0$ thì có chắc các cạnh phụ thuộc không? Chắc chắn. Những cạnh độc lập luôn bổ sung được thành một cơ sở của không gian. Trong cơ sở ấy, tích ngoài của chúng là một loại trên kệ, mà loại nào trên kệ cũng khác $0$. Vậy một phép nhân là đủ trả lời dứt khoát:

$$v_1,\ldots,v_k\ \text{độc lập}\quad\text{khi và chỉ khi}\quad v_1\wedge\cdots\wedge v_k\neq0.$$

Nói bằng con số: $k$ hàng độc lập khi và chỉ khi có ít nhất một định thức con cấp $k$ của chúng khác $0$. Nhờ vậy cũng tìm được hạng của một ma trận, tức là số hàng độc lập nhiều nhất có thể chọn. Với ba thanh trong thùng, định thức của cả ba hàng bằng $0$. Nhưng hai hàng đầu và hai cột đầu cho $1\cdot1-1\cdot0=1$. Vậy có hai thanh độc lập, và hạng bằng $2$.

Có một tấm rồi, cũng có thể hỏi một thanh có nằm trong mặt phẳng của nó không. Cạnh $w=(x,y,z)$ có nằm trong mặt phẳng của tấm hôm thứ Ba, tấm mang nhãn $1,3,6$ không? Có, khi và chỉ khi $w$ ghép với tấm ấy không thành hộp. Tích gồm ba mảnh, và ở mảnh giữa, $e_2$ phải đi qua $e_1$ mới về đúng chỗ:

$$w\wedge(e_{12}+3e_{13}+6e_{23})=(6x-3y+z)\,e_{123}$$

Vậy mặt phẳng ấy có phương trình $6x-3y+z=0$, đọc thẳng từ cái nhãn mà ra. Thanh $(1,3,3)$ cho $6-9+3=0$, nó nằm trong mặt phẳng, mà phải thế mới đúng, vì nó là đường chéo $u+v$ của tấm. Thanh $(1,1,1)$ cho $4$, nó chìa ra ngoài.

![Hình 5. Thanh nằm trong mặt phẳng của tấm thì cho số 0. Thanh chìa ra ngoài thì làm thành hộp, ở đây có thể tích 4. Các cạnh vẽ nét đứt nằm ở phía sau.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ hai tờ đơn đến một phép thử.](figs/06-vi.svg)

Cả hai khách đều nhận được cùng một kiện. Bức thư báo tin buồn nằm lại trong ngăn kéo của bác gác kho, cạnh vài bức khác cùng loại. Oliver ngồi cuộn lại các sợi chỉ, mất nhiều thì giờ hơn cả lúc tính.

::: {.verse}
**Ba thanh gỗ**

| Đơn ghi: một chiếc hộp.
| Trong thùng có ba thanh.
| Đem ghép vào một lượt,
| Kết quả ra thật nhanh.
|
| Không cần đinh, cần búa,
| Chẳng cần thước mà đo.
| Ra số 0 là bẹp,
| Khỏi dựng, khỏi phải dò.
:::

Sáng thứ Sáu, thang máy mở cửa mà bên trong không có kiện nào, chỉ có một tấm nhãn ghi sáu con số: $1,0,0,0,0,1$. Bác gác kho đeo kính vào rồi đi tìm cái tấm đã đánh rơi nó. Trong tay chỉ có mỗi cái nhãn, liệu có tìm lại được tấm không?

## Bí mật toán học

> **Tích ngoài:** có đúng một phép nhân các kiện hàng tuyến tính theo từng kiện trong hai kiện và xếp $v_1\wedge\cdots\wedge v_k$ với $w_1\wedge\cdots\wedge w_l$ thành một dãy. Phép nhân này có tính kết hợp.
>
> **Đổi chỗ:** với $\alpha\in\Lambda^kV$ và $\beta\in\Lambda^lV$ thì $\beta\wedge\alpha=(-1)^{kl}\,\alpha\wedge\beta$. Nếu $k$ lẻ thì $\alpha\wedge\alpha=0$.
>
> **Kiện cơ sở:** nếu $S$ và $T$ có chung một cạnh thì $e_S\wedge e_T=0$. Nếu không thì $e_S\wedge e_T=(-1)^m\,e_{S\cup T}$, trong đó $m$ là số cặp gồm $s$ trong $S$, $t$ trong $T$ mà $s>t$.
>
> **Đại số ngoài:** $\Lambda V=\Lambda^0V\oplus\Lambda^1V\oplus\cdots\oplus\Lambda^nV$ có số chiều $2^n$.
>
> **Các phép thử:** $v_1,\ldots,v_k$ độc lập khi và chỉ khi $v_1\wedge\cdots\wedge v_k\neq0$. Khi đó $w$ nằm trong không gian sinh bởi chúng khi và chỉ khi $w\wedge v_1\wedge\cdots\wedge v_k=0$.

Những điều này đúng trên mọi trường, với số chiều hữu hạn. Dấu $\oplus$ là tổng trực tiếp ở Chương 1: mỗi vector của $\Lambda V$ viết được theo đúng một cách thành tổng, mỗi ngăn góp một phần.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích ngoài | Hai dãy cạnh đứng nối nhau | Ghép kiện nhỏ thành kiện to |
| $(-1)^{kl}$ | Những sợi chỉ cắt nhau trên bàn | Biết dấu khi hai kiện đổi chỗ |
| $\omega\wedge\omega\neq0$ | Tổng của hai tấm không có cạnh chung | Nhận ra một tổng không phải là một tấm |
| $\Lambda V$ | Một kho có $2^n$ loại | Cộng và nhân mọi kiện hàng |
| Tích ngoài khác $0$ | Ba thanh dựng thành hộp | Thử tính độc lập bằng một phép nhân |
| $w\wedge\omega=0$ | Thanh nằm trong mặt phẳng | Lấy phương trình mặt phẳng từ nhãn |

## Thử nghĩ xem

1. Hãy viết $(e_1+e_4)\wedge e_2\wedge e_3$ sao cho số của các cạnh tăng dần. Các sợi chỉ cắt nhau ở mấy chỗ?
2. Với năm cạnh thì có bao nhiêu loại kiện hàng, trong đó bao nhiêu loại có số cạnh chẵn? Loại nào đổi chỗ với mọi kiện khác mà không đổi dấu?
3. Oliver nói: một tấm nhân với chính nó thì bằng $0$, mà mọi $\omega$ trong $\Lambda^2V$ đều làm từ các tấm, vậy bình phương của $\omega$ nào cũng bằng $0$. Sai ở đâu?

::: {.answers}
**Lời giải.** 1. $e_{123}+e_{234}$. Ở mảnh thứ hai, $4$ đứng trước $2$ và trước $3$, nên có hai chỗ cắt và dấu không đổi. 2. Có $2^5=32$ loại, một nửa trong đó, $1+10+5=16$, có số cạnh chẵn. Những loại này đi qua kiện nào cũng không đổi dấu, vì $k$ chẵn thì $kl$ chẵn. Có một loại lẻ cũng làm được thế, đó là kiện đủ $e_{12345}$: nó có sẵn mọi cạnh, nên tích của nó với kiện nào có cạnh cũng bằng $0$, theo cả hai thứ tự. 3. Khi bình phương một tổng, mỗi tấm còn gặp các tấm khác. Các bình phương thì mất, nhưng những mảnh gồm hai tấm khác nhau vẫn còn, và mỗi mảnh như thế có mặt hai lần với cùng một dấu.
:::

## Ghi chú lịch sử

**Truyện thần tiên và đại số.** William Kingdon Clifford viết cả một tập truyện thần tiên cho trẻ em, cuốn "The Little People". Ông thích đến dự tiệc của trẻ con và nghĩ ra trò mới cho chúng vui. Ở điểm này ông giống Charles Dodgson, người mà độc giả của "Alice" biết dưới tên Lewis Carroll. Năm 1878, ông công bố bài báo "Applications of Grassmann's extensive algebra", nói về các ứng dụng của đại số Grassmann. Trong đó xuất hiện những đại số mà ngày nay mang tên Clifford. Chúng tổng quát hóa đại số ngoài trong câu chuyện này. Ông mất vào năm sau, khi mới $33$ tuổi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Kingdon Clifford", MacTutor.*

**Từ lớp bụi lãng quên.** Năm 1862, Hermann Grassmann cho in lại lý thuyết về sự mở rộng dưới một dạng mới, vì cuốn sách năm 1844 hầu như không có người đọc. Trong lời tựa, ông viết rằng công trình này có thể lại nằm im "thêm mười bảy năm nữa hoặc lâu hơn", nhưng rồi sẽ đến lúc nó "được đưa ra khỏi lớp bụi lãng quên". Cuốn mới cũng không thuyết phục được các nhà toán học cùng thời. Ông dạy học ở một trường trung học tại Stettin và nghiên cứu tiếng Phạn. Lúc sinh thời, ông được biết đến nhờ nghiên cứu ngôn ngữ nhiều hơn là nhờ môn đại số này.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Günter Grassmann" và "Grassmann: 1862 extract", MacTutor.*
