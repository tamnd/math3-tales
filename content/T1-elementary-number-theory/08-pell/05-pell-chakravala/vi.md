---
title: Bánh xe tự quay
form: 2
quote: "Nó kêu cót két là đang nghĩ. Nó im thì xin gọi nó dậy."
by: "Mẩu giấy buộc ở tay quay, chữ của người cháu thứ hai"
---

Người Ấn Độ xưa làm việc ấy bằng một cái bánh xe, giáo sư Abel kể. Ông nói thế theo nghĩa bóng, như người ta nói bánh xe thời gian. Nhưng người cháu thứ hai vốn tin mọi thứ biết quay. Anh chạy ra cối xay cũ bên suối, và đến bữa sáng thì mang về một cái bánh xe đã sửa suốt đêm. Trên bánh xe có ba ô cửa sổ nằm thành hàng, và một tay quay chỉ vào một vòng số.

Ô thứ nhất là cạnh của thửa ruộng lớn, ô thứ hai là cạnh của thửa ruộng nhỏ, còn ô thứ ba là độ lệch, tức là $x^2-61y^2$. Anh đã đặt sẵn $8$, $1$ và $3$, vì $64$ bằng $61$ thêm $3$. Kéo tay quay thì cả ba số đều đổi. Anh nói cứ kéo đủ số lần là ô thứ ba hiện lên số $1$.

Oliver không tin lắm. Cặp $(8;\ 1)$ là một cặp sai. Nó lệch mất ba mét vuông. Làm sao một cái bánh xe lại biến được cặp sai thành cặp đúng, mà lúc nào cũng giữ được số nguyên?

![Hình 1. Bánh xe trước lượt quay đầu tiên và sau lượt ấy. Các số trong ô cửa sổ màu xanh, còn số 7 màu cam là chỗ tay quay chỉ vào.](figs/01-vi.svg)

## Tay quay làm gì

Hai cặp cưới nhau thì hai độ lệch nhân với nhau. Vậy muốn thay đổi độ lệch $3$, ta phải tìm cho cặp sai của mình một cặp thứ hai. Có cả một dãy cặp rất rẻ, là các cặp $(m;\ 1)$ với số $m$ tùy ý. Độ lệch của cặp ấy là $m^2-61$. Số $m$ chính là số mà tay quay chỉ vào. Bánh xe làm lễ cưới cho $(8;\ 1)$ với $(m;\ 1)$, và theo quy tắc cưới, cặp con là

$$(8m+61;\ \ 8+m)\quad\text{với độ lệch}\quad 3\,(m^2-61)$$

Đến đây độ lệch chỉ lớn thêm. Nhưng trong ấy có thừa số $3$. Nếu cả hai cạnh của cặp con đều chia hết cho $3$ thì ta chia. Khi đó các bình phương được chia cho $9$, độ lệch cũng được chia cho $9$, và còn lại $\frac{m^2-61}3$. Bánh xe chỉ có một mẹo ấy thôi: cưới, rồi chia cho độ lệch cũ.

Độ lệch mới phải nhỏ, người cháu thứ hai nghĩ. Vậy $m^2$ phải càng gần $61$ càng tốt, tức là $m=8$. Anh kéo.

## Bánh xe kẹt

Trong thân gỗ có tiếng rên. Ô thứ ba hiện lên số $1$. Rồi từ khe bên dưới rơi ra một dải cỏ rộng bằng một phần ba thửa ruộng. Bà công chứng viên nhặt lên và hỏi cái này của ai.

Hai ô kia hiện $41\frac23$ và $5\frac13$. Tính thử thì hai cạnh ấy cho độ lệch $1$ thật. Nhưng di chúc đòi số mét nguyên.

Dưới đây là những gì bánh xe hiện ra với năm số nằm gần căn bậc hai của $61$ nhất, căn ấy vào khoảng $7{,}8$:

| Tay quay $m$ | Ô thứ nhất $\frac{8m+61}3$ | Ô thứ hai $\frac{8+m}3$ | Ô thứ ba $\frac{m^2-61}3$ |
|---:|---:|---:|---:|
| 6 | $36\frac13$ | $4\frac23$ | $-8\frac13$ |
| **7** | **39** | **5** | **−4** |
| 8 | $41\frac23$ | $5\frac13$ | 1 |
| 9 | $44\frac13$ | $5\frac23$ | $6\frac23$ |
| **10** | **47** | **6** | **13** |

Ở số $7$ mọi thứ đều ổn: $39^2=1521$ và $61\cdot25=1525$, vậy độ lệch là $-4$. Ở số $10$ cũng ổn, nhưng độ lệch là $13$. Vậy quy tắc cho tay quay là thế này. Trước hết gạch bỏ mọi chỗ làm bánh xe kẹt. Trong những chỗ còn lại, lấy số có bình phương gần $61$ nhất.

::: {.verse}
**Bánh xe kẹt**

| Để tay quay số tám,
| Bánh xe rên một hồi.
| Ô ba thì sáng loáng,
| Hai ô kia vỡ rồi.
|
| Khe rơi ra mảnh ruộng
| Một phần ba, cỏ xanh.
| Bà cầm lên, bà hỏi:
| "Ai ký nhận cho nhanh?"
|
| Thôi quay về số bảy,
| Dẫu tám gần hơn nhiều.
| Ba ô đều nguyên vẹn,
| Lệch bốn, có bao nhiêu!
:::

## Hỏi một ô là đủ

Hãy nhìn dọc cột ở giữa. Ở số $7$ và số $10$, cột ấy có số nguyên, và khi đó cả hàng đều là số nguyên. Vậy người quay không cần thử cả ba ô, chỉ thử ô thứ hai, là ô dễ nhất: $8+m$ có chia hết cho $3$ không? Vậy những chỗ tốt trên vòng số là $1;\ 4;\ 7;\ 10$ và cứ thế, mỗi lần thêm ba.

![Hình 2. Các chỗ đặt tay quay. Ở những chỗ màu cam thì bánh xe quay được, và bên dưới là độ lệch mới. Ta lấy số có bình phương gần 61 nhất.](figs/02-vi.svg)

Nhưng vì sao hai ô kia phải nghe theo ô giữa? Hãy xem ô thứ ba khi $m=7$. Nó cần $49-61$ chia hết cho $3$. Mà $61$ là $64-3$, nên $49-61=49-64+3=(7+8)(7-8)+3$. Phần đầu chứa số $15$ của ô giữa, là bội của $3$, còn phần sau chính là $3$.

Với mọi số khác cũng vậy. Ta viết $x$, $y$ và $k$ cho ba số trong ba ô, $d$ cho số thửa ruộng, và giả sử $x+ym$ chia hết cho $k$.

Xét ô thứ ba trước. Nó cần $m^2-d$ chia hết cho $k$. Khi $y$ khác $1$, ta nhân với $y^2$ rồi dùng $dy^2=x^2-k$:

$$y^2(m^2-d)=(ym)^2-x^2+k=(ym+x)(ym-x)+k$$

Ở vế phải, cả hai phần đều chia hết cho $k$, phần đầu là vì có chứa $x+ym$. Vậy $y^2(m^2-d)$ chia hết cho $k$. Bây giờ phải bỏ $y^2$ đi. Được phép bỏ nếu $y$ và $k$ không có ước chung nào ngoài $1$. Giả sử có một số nguyên tố là ước của cả hai. Khi đó nó cũng là ước của $x^2=dy^2+k$, nên là ước của $x$. Nếu $x$ và $y$ không có ước chung thì điều ấy không xảy ra, và $k$ buộc phải là ước của thừa số còn lại, $m^2-d$.

Giờ đến ô thứ nhất. Nó được ghép từ hai thứ ta đã biết:

$$xm+dy=m\,(x+ym)-y\,(m^2-d)$$

Cả hai phần đều chia hết cho $k$, nên vế trái cũng thế.

![Hình 3. Chứng minh đi từ ô thứ hai sang ô thứ ba, rồi từ đó đến ô thứ nhất. Bên dưới là các số của lượt quay đầu tiên, tay quay ở số 7.](figs/03-vi.svg)

Điều kiện về ước chung là cần thiết. Có người có thể bắt đầu với $(16;\ 2)$. Đó là cặp $(8;\ 1)$ nhân đôi, và độ lệch của nó là $256-244=12$. Để tay quay ở số $10$: $16+2\cdot10=36$, chia hết cho $12$. Ô giữa hiện số $3$. Thế mà bánh xe vẫn kẹt, vì ô thứ nhất là $23\frac12$ và ô thứ ba là $3\frac14$.

Bản thân bánh xe thì không bao giờ tạo ra cặp như vậy. Lấy hai cạnh cũ nhân chéo với hai cạnh mới: $8\cdot5-1\cdot39=1$. Số nào là ước của cả $39$ lẫn $5$ thì cũng phải là ước của số $1$ này. Lượt nào cũng thế, vì $x\,(x+ym)-y\,(xm+dy)=x^2-dy^2=k$, và chia cho độ lệch xong thì còn lại $1$ hoặc $-1$. Vậy lúc nào cũng quay tiếp được.

## Một vòng cho số mười ba

Với số sáu mươi mốt, các con số chẳng mấy chốc sẽ dài, nên người cháu thứ hai đặt bánh xe cho mười ba thửa ruộng trước đã. Căn bậc hai của $13$ vào khoảng $3{,}6$, vì thế anh bắt đầu với $(4;\ 1)$, cặp này lệch $16-13=3$. Bây giờ có lúc độ lệch là số âm. Khi ấy ta chia hai cạnh cho độ lệch đã bỏ dấu, tức là cho $3$ chứ không cho $-3$, để hai cạnh vẫn dương. Chỉ ở ô thứ ba thì dấu mới được tính. Ở mỗi lượt, Alice tìm các chỗ tốt của tay quay rồi lấy số có bình phương gần $13$ nhất.

| Lượt | Tay quay | Ô thứ nhất | Ô thứ hai | Ô thứ ba |
|---:|---:|---:|---:|---:|
| đầu | | 4 | 1 | 3 |
| 1 | 2 | 7 | 2 | −3 |
| 2 | 4 | 18 | 5 | −1 |
| 3 | 4 | 137 | 38 | −3 |
| 4 | 2 | 256 | 71 | 3 |
| 5 | 4 | 649 | 180 | 1 |

Sau năm lượt, trên bánh xe là cặp $(649;\ 180)$, cặp mà hồi trước ta tìm mãi mới ra. Hai cạnh cứ lớn dần, nhưng ô thứ ba thì vẫn nhỏ. Đó là nhờ tay quay. Các chỗ tốt cách nhau $k$ đơn vị, nên bao giờ cũng có một chỗ không xa căn. Khi ấy $m^2-d$ không lớn, mà nó lại còn được chia cho $k$.

Quay thêm một lượt nữa thì ô thứ ba lại hiện số $3$, và các độ lệch lặp lại theo đúng thứ tự cũ. Cách làm quay vòng như thế gọi là phương pháp tuần hoàn. Người Ấn Độ có tên riêng cho nó: **chakravala**.

![Hình 4. Ô thứ ba khi có mười ba thửa ruộng. Sau số 1 lại đến số 3 ban đầu.](figs/04-vi.svg)

## Mười ba lượt cho số sáu mươi mốt

Rồi đến số sáu mươi mốt. Ô thứ ba không lần nào vượt quá $5$, dù ở phía dương hay phía âm. Sau sáu lượt, nó là $-1$. Sau mười ba lượt, nó là $1$, còn hai ô kia là $1\,766\,319\,049$ và $226\,153\,980$. Từ đầu đến cuối, người quay chỉ phải chia cho $3$, $4$ và $5$, hoặc cho $1$.

![Hình 5. Ô thứ ba khi có sáu mươi mốt thửa ruộng, từ lúc đầu đến lượt thứ mười ba. Qua số −1, các độ lệch trở lại theo thứ tự ngược.](figs/05-vi.svg)

Đó vẫn là con số khổng lồ mà ngọn tháp đã cho, nhưng ngọn tháp cần hai mươi hai tầng. Alice đặt hai danh sách cạnh nhau. Cặp nào của bánh xe cũng có trên ngọn tháp. Nhưng bánh xe bỏ qua một số cặp, trước hết là $7/1$, rồi $125/16$, rồi $1070/137$. Oliver tìm ra đó là những cặp nào. Trong ngọn tháp của số $61$, hễ một tầng ghi số $1$ thì bánh xe không dừng ở tầng ngay dưới nó. Tầng ghi số $1$ chỉ là một bước ngắn, và bánh xe gộp bước ấy với bước liền trước. Với số mười ba, nơi có bốn số $1$ đứng liền nhau, quy tắc này không đúng.

![Hình 6. Hai mươi hai tầng của ngọn tháp cho số 61. Kể cả lúc đầu, bánh xe dừng ở 14 tầng màu xanh và nhảy qua 8 tầng màu trắng. Các số nhỏ màu xám đếm tầng.](figs/06-vi.svg)

Còn có thể đỡ công hơn nữa. Nếu ô thứ ba hiện $-1$, hoặc $2$, hoặc $-2$, thì không cần quay tiếp. Ta bình phương cặp số, như đã làm bằng phấn trên cửa nhà kho, và thế là xong.

| Số thửa ruộng | Số tầng của tháp | Số lượt quay | Số lượt đến khi bình phương được |
|---:|---:|---:|---:|
| 13 | 10 | 5 | 2 |
| 61 | 22 | 13 | 6 |
| 67 | 10 | 7 | 3 |
| 103 | 12 | 7 | 3 |

Vậy là họ đã làm như thế khi chưa có ngọn tháp. Họ không cần một chữ số thập phân nào của căn, và cả bài tính viết vừa một tấm bảng con.

Có một câu hỏi mà người cháu thứ hai không thích nghe. Có phải bao nhiêu thửa thì số $1$ cũng hiện ra không? Anh đã thử hai mươi số, và cả hai mươi lần nó đều hiện, nhưng như thế chưa phải là chứng minh. Người ta đã chứng minh được rằng bánh xe bao giờ cũng tới nơi. Chứng minh ấy dài, ta không trình bày ở đây. Điều ta đã chứng minh là quay bao lâu thì ba ô vẫn là số nguyên.

## Con đường đã đi

![Hình 7. Từ một cặp sai đến con số khổng lồ, bằng những bước nhỏ.](figs/07-vi.svg)

Buổi chiều, người ta dùng bánh xe để đánh bơ, và nó làm tốt, trừ lúc tay quay chỉ số $8$. Bà công chứng viên đọc hai lần những gì hiện trong các ô rồi ghi lại. Bên cạnh, bà chép bài thơ mà người cháu thứ hai vẫn đọc để đếm lượt quay:

::: {.verse}
**Mười ba lượt quay**

| Cặp sai xin chớ vứt đi,
| Cưới cho nó một cặp gì rẻ thôi.
| Ô hai mà đã nguyên rồi,
| Thì ô bên cạnh, cả đôi, cũng lành.
| Căn kia có số vây quanh,
| Chỗ không kẹt, lệch ít, giành về tay.
| Cạnh dài thêm mỗi lượt quay,
| Mười ba lượt, số một ngay ô ba.
:::

Nhưng bà đã dừng lại ở lượt thứ sáu. Lúc ấy ô thứ ba là $-1$, và cặp số là $(29\,718;\ 3805)$. Những cạnh như thế thì người ta còn đi bộ hết được. Chỉ có điều, thửa ruộng lớn khi ấy nhỏ hơn sáu mươi mốt thửa kia một mét vuông, chứ không lớn hơn. Đó là di chúc của ai vậy?

## Bí mật toán học

> **Định lý (một lượt quay chakravala).** Cho $x^2-d\,y^2=k$ với $k\ne0$, trong đó $x$ và $y$ không có ước chung nào ngoài $1$ (nguyên tố cùng nhau). Lấy số nguyên $m$ sao cho $x+ym$ chia hết cho $k$. Khi đó
>
> $$x'=\frac{xm+dy}{|k|},\qquad y'=\frac{x+ym}{|k|},\qquad k'=\frac{m^2-d}{k}$$
>
> là các số nguyên, $x'$ và $y'$ không có ước chung nào ngoài $1$, và $x'^2-d\,y'^2=k'$.
>
> **Phương pháp.** Bắt đầu với $x$ là số nguyên gần $\sqrt d$ nhất và $y=1$. Ở mỗi lượt, trong các số $m>0$ dùng được, chọn số làm cho $|m^2-d|$ nhỏ nhất. Dừng lại khi $k=1$.

Cách đọc các ký hiệu: $x'$, đọc là "x phẩy", là số mới trong ô của $x$. $|k|$ là $k$ bỏ dấu, chẳng hạn $|{-4}|=4$. Hai cạnh mới không có ước chung là vì $xy'-yx'=\pm1$. Phương pháp này bao giờ cũng đi đến $k=1$. Điều đó đúng, nhưng ở đây ta chưa chứng minh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cưới cặp sai với $(m;\ 1)$ | Tay quay | Đổi độ lệch mà không phải làm lại từ đầu |
| Rồi chia cho độ lệch cũ | Cặp con được rút gọn | Giữ độ lệch nhỏ trong khi các cạnh lớn lên |
| Chỉ hỏi ô thứ hai | Một dây nối từ ô này sang ô kia | Thử một số thay vì ba |
| $x$ và $y$ không có ước chung | $(16;\ 2)$ làm kẹt bánh xe | Điều kiện mà chứng minh dựa vào |
| Số $m$ dùng được, có $m^2$ gần $d$ nhất | Chỗ màu cam trên vòng số | Ít lượt quay, chia cho số nhỏ |

## Thử nghĩ xem

1. Với $67$ thửa ruộng, ta bắt đầu từ $(8;\ 1)$ và độ lệch là $-3$. Những chỗ nào của tay quay dùng được, và ta lấy chỗ nào?
2. Với số $13$, sau hai lượt thì ô thứ ba là $-1$. Làm sao để xong việc mà không quay tiếp?
3. Có người nói: "Bánh xe đã chạy đúng với hai nghìn số đầu tiên, vậy nó luôn luôn đúng." Bạn sẽ trả lời thế nào? Còn về từng lượt quay thì ta biết chắc điều gì?

::: {.answers}
**Lời giải.** 1. $8+m$ phải là bội của $3$, nên $m=1;\ 4;\ 7;\ 10;\ \ldots$ Các giá trị của $m^2-67$ là $-66$; $-51$; $-18$; $33$. Ta lấy $7$ và được $(41;\ 5)$ với độ lệch $-18/(-3)=6$. 2. Ta bình phương $18+5\sqrt{13}$: $18^2+13\cdot25=649$ và $2\cdot18\cdot5=180$. 3. Số hai nghìn lẻ một thì chưa ai hỏi. Điều biết chắc là mỗi lượt quay với số $m$ dùng được luôn cho các số nguyên khớp với nhau, và hai cạnh không có ước chung. Còn việc bánh xe tới nơi thì cần một chứng minh riêng.
:::

## Ghi chú lịch sử

**Sáu mươi mốt, hai lần.** Năm 1150, nhà toán học Ấn Độ Bhaskara II trình bày phương pháp tuần hoàn. Một trong các ví dụ của ông là phương trình với số $61$. Ông để tay quay ở số $7$, tìm được cặp $(39;\ 5)$ với độ lệch $-4$, rồi thôi không quay nữa. Với độ lệch $4$ hoặc $-4$, Brahmagupta đã có sẵn một lối tắt. Thế là chỉ sau một lượt quay, ông đi đến cặp số có $1\,766\,319\,049$. Năm trăm năm sau, vào năm 1657, Pierre de Fermat thách đố các nhà toán học châu Âu, và một trong các bài toán của ông là đúng phương trình ấy, đúng số $61$ ấy. Họ không hề biết đến công trình của người Ấn Độ.

*Nguồn: MacTutor, "Pell's equation".*

**Một phương pháp không kèm chứng minh.** Bhaskara II nói rằng các ô cùng nguyên một lượt, nhưng ông không nêu lý do. Có lẽ nhờ kinh nghiệm chứ không nhờ chứng minh mà ông biết bánh xe sẽ tới nơi. Gặp $-1$, $2$, $-2$, $4$ hoặc $-4$, ông rời bánh xe và đi lối tắt. Đến thế kỷ 14, Narayana viết lời bình giải cho cuốn sách của ông và quay bánh xe cho số $103$ và số $97$. Với số $103$, ô thứ ba lần lượt là $-3$; $-6$; $9$ và $2$, rồi bình phương là xong.

*Nguồn: MacTutor, "Pell's equation".*
