---
title: Đỏ trên xanh khác xanh trên đỏ
form: 2
quote: "Cỏ khô rất ngon. Tôi chỉ thắc mắc mình đã làm gì mà được đãi như thế."
by: "Thị trưởng, trong thư cảm ơn gửi bến cảng"
---

Bến cảng đã rải cỏ khô lên tấm thảm đỏ và đặt sẵn một xô nước bên cạnh, vì tháp tín hiệu báo có một con bò sắp đến. Đúng mười giờ, thị trưởng bước từ phà xuống. Ông nhìn đống cỏ, rồi nhìn xô nước, và vốn là người lịch sự, ông cúi xuống uống một ngụm.

Tín hiệu ấy phát đi từ căn phòng tròn trên đỉnh tháp. Ở đó ông Fendrisk, người phụ trách cờ hiệu, trông coi một cột cờ, một cuốn sách và một chiếc tủ mười hai ngăn kéo. Lúc nào ông cũng nói như hét, vì suốt bốn mươi năm ông chỉ trò chuyện với những người ở cách mình hai dặm. Ai lại gần, ông liền lùi một bước. Sáng hôm ấy cô bé Alice và cậu bạn Oliver lên tháp giúp ông. "ĐỎ, XANH, VÀNG!" ông Fendrisk hô, và Oliver buộc đúng ba lá cờ ấy vào dây rồi kéo lên. Khổ nỗi cậu buộc từ nhầm đầu dây, thành ra lá vàng lại bay ở trên cùng.

Tín hiệu bao giờ cũng đọc từ trên xuống. Trên tháp này, thứ tự cũng là một phần của lời nhắn.

| Trên cùng | Ở giữa | Dưới cùng | Bến cảng đọc được |
|---|---|---|---|
| đỏ | xanh | vàng | "Thị trưởng sắp đến" |
| vàng | xanh | đỏ | "Một con bò sắp đến" |

![Hình 1. Cùng ba lá cờ trên hai cột. Cột bên trái báo thị trưởng, cột bên phải báo con bò.](figs/01-vi.svg)

::: {.verse}
**Đọc từ trên xuống**

| Đỏ trên thì trải thảm ra,
| Đỏ nằm ở dưới, thế là bò sang.
| Vẫn là đỏ với xanh, vàng,
| Chỉ thay thứ tự, tin càng khác xa.
:::

Sau buổi sáng đó, ông Fendrisk muốn có một cuốn sách tín hiệu mới. Sách phải ghi mọi tín hiệu mà số cờ của ông tạo ra được, mỗi tín hiệu đúng một lần, để từ nay không ai phải đoán nữa. Cuốn sách ấy cần bao nhiêu dòng? Và làm sao biết chắc mình không bỏ sót dòng nào?

## Một ngăn kéo, ba lá cờ

Trước khi đếm, phải nói rõ mình đếm cái gì. Ngăn kéo đầu tiên của chiếc tủ đựng sáu lá cờ, mỗi loại một lá. Giữa lá cờ có khâu một con số: 1 là đỏ, 2 là xanh dương, 3 là vàng, 4 là trắng, 5 là đen, 6 là cờ sọc. Một tín hiệu gồm ba lá trong số đó, treo lá nọ dưới lá kia. Hai tín hiệu chỉ được coi là giống nhau nếu lá trên cùng, lá giữa và lá dưới cùng đều giống nhau.

Riêng ba lá đỏ, xanh, vàng đã treo được sáu tín hiệu, không cái nào trùng cái nào.

![Hình 2. Tất cả tín hiệu dùng ba lá 1, 2 và 3. Có sáu thứ tự.](figs/02-vi.svg)

Với cả ngăn kéo thì Oliver tính rất nhanh. Cậu bảo: trên cùng có sáu cách chọn, ở giữa sáu cách, dưới cùng sáu cách, vậy là $6\cdot6\cdot6=216$. Rồi cậu định treo dòng đầu tiên trong danh sách của mình, đỏ, đỏ, đỏ, và cứ đứng ngẩn trước ngăn kéo với một lá cờ đỏ duy nhất trên tay.

Con số của cậu đếm đúng, nhưng đếm một thứ khác: số tín hiệu của một ngăn kéo có mỗi loại cờ ba lá. Trong ngăn kéo này, mỗi loại chỉ có một. Vậy ta lần lại từng chỗ. Chỗ trên cùng có sáu lá để chọn. Treo xong một lá thì trong ngăn còn năm, lá nào trong năm lá ấy cũng treo được vào giữa. Thế là có $6\cdot5=30$ cách mở đầu. Sau mỗi cách mở đầu, ngăn kéo còn bốn lá cho chỗ dưới cùng. Theo quy tắc nhân ở Chương 1, khi cách mở đầu nào cũng có cùng một số cách đi tiếp thì ta được phép nhân. Tổng cộng có

$$6\cdot5\cdot4=120$$

tín hiệu. Nếu lá trên cùng là đỏ, năm lá còn lại sẽ khác với khi lá trên cùng là xanh. Còn những lá nào là tùy lá đã chọn, nhưng còn mấy lá thì lúc nào cũng vậy. Phép nhân chỉ cần biết còn mấy lá.

![Hình 3. Một lượt chọn cờ. Những lá còn lại thay đổi theo lựa chọn, nhưng lúc nào cũng còn năm, rồi còn bốn.](figs/03-vi.svg)

![Hình 4. Đủ 120 tín hiệu, viết bằng số. Mỗi khối có chung lá trên cùng, và khối nào cũng có 20 tín hiệu. Thị trưởng 123 và con bò 321 có màu cam.](figs/04-vi.svg)

Một **chỉnh hợp chập $k$ của $n$** là một danh sách gồm $k$ thứ khác nhau lấy từ $n$ thứ cho trước. Hai danh sách khác thứ tự là hai chỉnh hợp khác nhau. Mỗi tín hiệu là một chỉnh hợp chập 3 của 6 lá cờ. Số chỉnh hợp này có ký hiệu riêng, $6^{\underline3}$, đọc là "sáu giảm ba". Nét gạch dưới số 3 nhắc rằng cứ sang một thừa số lại giảm đi một. Bỏ nét gạch ấy đi, ta được lũy thừa $6^3$, tức là con số 216 của Oliver. Sách giáo khoa thường viết số này là $A_6^3$, và viết $A_n^k$ khi có $n$ thứ và $k$ chỗ.

Có $n$ thứ và $k$ chỗ thì có $k$ thừa số:

$$n^{\underline k}=n\,(n-1)\,(n-2)\cdots(n-k+1)$$

Thừa số cuối trông hơi lạ, nhưng chỉ cần hỏi trong ngăn kéo còn gì là tìm ra. Khi đến lượt chỗ cuối cùng, ta đã dùng $k-1$ thứ, nên còn $n-(k-1)$ thứ, tức là $n-k+1$. Với sáu lá cờ và ba chỗ, đó là $6-3+1=4$.

## Cột cờ trống và lá cờ thứ bảy

Treo ba lá chỉ là thói quen của tháp này. Với độ dài khác, công thức vẫn trả lời được.

| Số lá trên dây | Các thừa số | Số tín hiệu |
|---|---|---|
| 0 | không có | 1 |
| 1 | $6$ | 6 |
| 2 | $6\cdot5$ | 30 |
| 3 | $6\cdot5\cdot4$ | 120 |
| 6 | $6\cdot5\cdot4\cdot3\cdot2\cdot1$ | 720 |
| 7 | $6\cdot5\cdot4\cdot3\cdot2\cdot1\cdot0$ | 0 |

Dòng đầu của bảng không hề nhầm. Có đúng một cách để không treo gì cả, và từ bến cảng ai cũng nhìn thấy: cột cờ trống nghĩa là "Tôi không có gì để nói". Ông Fendrisk hiếm khi dùng đến tín hiệu này. Vì thế người ta quy ước $n^{\underline0}=1$. Dòng cuối cũng đúng. Đến chỗ thứ bảy thì ngăn kéo đã rỗng, thừa số bằng $0$, và không có tín hiệu nào như thế.

Nếu cả sáu lá đều được kéo lên thì chẳng còn phải chọn lá nào, chỉ còn thứ tự. Một chỉnh hợp dùng hết cả $n$ thứ gọi là một **hoán vị** của chúng. Số hoán vị là

$$n!=n\,(n-1)\cdots2\cdot1$$

đọc là "$n$ giai thừa". Sáu lá cờ có $6!=720$ hoán vị.

Hai con số 120 và 720 ăn khớp với nhau. Lấy một tín hiệu ba lá bất kỳ rồi treo ba lá còn lại xuống dưới theo một thứ tự nào đó. Có $3!=6$ cách treo, nên mỗi tín hiệu là phần đầu của đúng sáu hoán vị, và $120\cdot6=720$. Đọc ngược lại, ta được công thức thứ hai cho số chỉnh hợp, đúng với mọi $k$ từ $0$ đến $n$:

$$n^{\underline k}=\frac{n!}{(n-k)!}$$

Khi $k=n$, mẫu số là $0!$. Người ta quy ước $0!=1$, vì khi không có gì để sắp xếp thì cũng chỉ có một cách sắp xếp, và nhờ vậy công thức vẫn đúng.

![Hình 5. Tín hiệu 1, 2, 3 là phần đầu của sáu hoán vị của cả sáu lá cờ.](figs/05-vi.svg)

Ông Fendrisk rất muốn treo thử cho bằng hết. Giả sử mỗi phút ông treo một tín hiệu, không ngủ và cũng không ăn tối, thì để treo đủ mọi thứ tự của một bộ cờ ông cần chừng này thời gian:

| Số lá, dùng hết | Số hoán vị | Thời gian |
|---|---|---|
| 3 | 6 | 6 phút |
| 6 | 720 | 12 giờ |
| 8 | 40 320 | 28 ngày |
| 10 | 3 628 800 | 2520 ngày, gần 7 năm |

Cứ thêm một lá cờ thì thời gian lại nhân với số lá cờ sau khi thêm.

## Dòng kế tiếp trong sách

Con số cho biết sách phải dài bao nhiêu, chứ không cho biết phải viết gì vào đó. Về chuyện này ông Fendrisk theo thứ tự của từ điển. Trước hết so lá trên cùng, rồi đến lá ngay dưới nó, cứ thế mà so, số nhỏ hơn thì đứng trước.

Ông tập trước với cột cờ nhỏ ở bến, nơi lúc nào cũng treo đủ bốn lá 1, 2, 3 và 4. Cuốn sách của cột này có $4!=24$ dòng. Dòng đầu là 1234, các số chỉ tăng. Dòng cuối là 4321, các số chỉ giảm. Viết đến giữa chừng, ông dừng bút. Dòng cuối cùng ông vừa viết là 2431. Sau nó là dòng nào?

| Bước | Việc phải làm | Dòng chữ số |
|---|---|---|
| 1 | Từ cuối dòng đi sang trái chừng nào số còn tăng: 1, 3, 4. Tiếp theo là 2, nhỏ hơn 4. Dừng ở đó. | **2** 4 3 1 |
| 2 | Trong những số đứng bên phải nó, tìm số nhỏ nhất mà vẫn lớn hơn 2. Đó là 3. | 2 4 **3** 1 |
| 3 | Đổi chỗ hai số ấy cho nhau. | 3 4 2 1 |
| 4 | Viết ngược lại cả đoạn đứng bên phải chỗ vừa dừng. | 3 1 2 4 |

![Hình 6. Từ 2431 sang dòng kế tiếp là 3124. Cột càng cao thì số càng lớn.](figs/06-vi.svg)

Vì sao giữa hai dòng này không sót dòng nào? Đoạn đuôi 431 giảm từ đầu đến cuối. Trong mọi thứ tự của 4, 3 và 1, đó là thứ tự đứng sau cùng, nên không còn dòng nào bắt đầu bằng 2 nữa. Số đứng đầu phải tăng, nhưng tăng ít nhất có thể, vì vậy 3 thế chỗ 2. Còn lại 1, 2 và 4, và trong các dòng bắt đầu bằng 3, dòng đầu tiên xếp ba số ấy tăng dần. Sau khi đổi chỗ, đoạn đuôi là 4, 2, 1. Đoạn ấy vẫn giảm, cho nên chỉ cần viết ngược lại là xong.

Lúc nào đoạn đuôi cũng vẫn giảm. Số 2 vào đúng chỗ số 3 vừa rời đi. Những số đứng trước chỗ ấy lớn hơn 3, nên cũng lớn hơn 2. Những số đứng sau chỗ ấy nhỏ hơn 2, vì trong đuôi, 3 là số nhỏ nhất mà vẫn lớn hơn 2.

Chỗ dừng cũng có thể nằm ở giữa dòng. Sau dòng 1243, ta đi qua 3 và 4 rồi dừng ở 2. Đổi 2 với 3 thì được 1342, viết ngược đuôi 42 thì được 1324. Số 1 đứng trước chỗ dừng giữ nguyên, vì vẫn còn những dòng sau bắt đầu bằng 1. Chỉ riêng 4321 không có chỗ nào để dừng, và sách kết thúc ở đó. Một cuốn sách mở đầu bằng dòng đầu tiên, từ mỗi dòng đi sang đúng dòng kế tiếp và kết thúc bằng dòng cuối cùng thì không thể thiếu dòng nào.

![Hình 7. Cuốn sách của cột cờ nhỏ với 24 dòng. Hai dòng trong ví dụ được đánh dấu.](figs/07-vi.svg)

Cuốn sách lớn cũng viết theo thứ tự ấy, sáu khối, mỗi khối hai mươi dòng. Thị trưởng, 123, đứng ở dòng 1, còn con bò, 321, ở dòng 45. Sau con bò là dòng nào? Trong 321 không có chỗ nào để dừng, vậy mà sách vẫn còn, vì trong ngăn kéo còn ba lá cờ. Ông Fendrisk bèn viết thêm ba lá ấy vào sau tín hiệu, theo thứ tự giảm: 321654. Đó là hoán vị cuối cùng trong sáu hoán vị bắt đầu bằng 321. Bây giờ ta đi qua 4, 5, 6 và dừng ở 1. Trong đuôi, số nhỏ nhất lớn hơn 1 là 4, và quy tắc cho 324156. Vậy tín hiệu kế tiếp là 324.

## Con đường đã đi

![Hình 8. Từ đống cỏ khô trên thảm đến một cuốn sách không thiếu dòng nào.](figs/08-vi.svg)

Có 120 tín hiệu, vì chỗ thứ nhất có sáu lựa chọn, chỗ thứ hai lúc nào cũng còn năm và chỗ thứ ba lúc nào cũng còn bốn. Sách không thiếu dòng nào, vì sách đi từ dòng đầu đến dòng cuối, và sau mỗi dòng là đúng dòng kế tiếp.

::: {.verse}
**Dòng kế tiếp**

| Lần từ cuối, số tăng dần,
| Gặp con số nhỏ, dừng chân lại liền.
| Tìm trong đuôi số kề trên,
| Đổi rồi viết ngược đuôi liền phía sau.
| Dòng nào giảm suốt từ đầu,
| Ông ơi, cất bút, còn đâu dòng nào!
:::

Sách viết xong, ông Fendrisk lại thấy trên bàn một danh sách nữa, ghi tên bốn người chèo thuyền: bác thợ bánh, bác hoa tiêu, Edmund, Oliver. Bên dưới có ai đó viết thêm: Oliver, Edmund, bác hoa tiêu, bác thợ bánh. Ông chấm bút vào lọ mực, định ghi đội thứ hai thành một dòng riêng. Nhưng đó có phải là đội thứ hai không?

## Bí mật toán học

> **Chỉnh hợp.** Một chỉnh hợp chập $k$ của $n$ thứ là một danh sách gồm $k$ thứ khác nhau lấy từ $n$ thứ ấy, có kể thứ tự. Số chỉnh hợp là
>
> $$n^{\underline k}=n\,(n-1)\cdots(n-k+1),\qquad n^{\underline0}=1$$
>
> Một hoán vị của $n$ thứ là một chỉnh hợp dùng hết cả $n$ thứ. Có $n!=n\,(n-1)\cdots2\cdot1$ hoán vị, và $0!=1$.
>
> Nếu mỗi thứ được phép lặp lại thì có $n^k$ danh sách độ dài $k$.

*Cách đọc các ký hiệu.* $n^{\underline k}$ là tích của $k$ thừa số, bắt đầu từ $n$ rồi mỗi lần giảm đi một. Tích ấy gọi là giai thừa giảm, sách giáo khoa viết là $A_n^k$. Trong chuyện lá cờ, $n=6$ và $k=3$. Nếu $k$ lớn hơn $n$ thì có một thừa số bằng $0$, và cả tích bằng $0$. Nếu $k$ không lớn hơn $n$ thì $n^{\underline k}=\frac{n!}{(n-k)!}$.

*Vì sao đúng.* Dù những chỗ đầu được điền thế nào, số thứ còn lại vẫn như nhau: mỗi bước bớt đi một. Vì vậy quy tắc nhân được phép nhân các con số ấy với nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chỉnh hợp | Ba lá cờ trên dây, đọc từ trên xuống | Tín hiệu, mật khẩu không lặp ký tự, ba người về đầu trong cuộc chạy |
| Giai thừa giảm | Ngăn kéo cứ mỗi bước lại vơi đi một lá | Đếm mà không cần liệt kê |
| Hoán vị | Kéo hết cờ lên, chỉ còn chuyện thứ tự | Xếp người đứng chờ, xếp chỗ ngồi, thứ tự các quân bài |
| Được phép lặp lại | Ngăn kéo có nhiều lá mỗi loại | Khóa số: ở đây phải dùng $n^k$ |
| Dòng kế tiếp | Đoạn đuôi giảm, nên số đứng trước nó phải lớn lên | Viết ra mọi thứ tự mà không sót |

## Thử nghĩ xem

1. Mười người thi chạy, không có hai người nào về cùng lúc. Có bao nhiêu khả năng cho ba vị trí đầu?
2. Ngăn kéo thứ hai có rất nhiều cờ của mỗi loại trong sáu loại. Bao nhiêu tín hiệu ba lá có ít nhất hai lá cùng loại?
3. Trong sách của cột cờ nhỏ, sau dòng 1432 là dòng nào? Còn trong cuốn sách lớn, ba lá lấy từ sáu lá, dòng cuối cùng là dòng nào?

::: {.answers}
**Lời giải.** 1. $10\cdot9\cdot8=720$, vì người về nhất có mười khả năng, về nhì có chín, về ba có tám. 2. Tất cả có $6^3=216$ tín hiệu. Trong đó 120 tín hiệu có ba lá khác nhau. Vậy có $216-120=96$ tín hiệu có ít nhất hai lá cùng loại. 3. Đoạn đuôi 432 giảm, đứng trước nó là 1. Số nhỏ nhất lớn hơn 1 là 2, đổi chỗ được 2431, viết ngược đoạn đuôi thì được 2134. Dòng cuối của cuốn sách lớn là 654. Viết thêm cờ trong ngăn kéo vào sau thì được 654321, giảm từ đầu đến cuối.
:::

## Ghi chú lịch sử

**Một từ có sẵn trong sổ.** Trước trận Trafalgar năm 1805, đô đốc Nelson muốn nhắn cả hạm đội rằng nước Anh tin mỗi người sẽ làm tròn bổn phận. Ông dùng từ "confides" (tin chắc). Viên sĩ quan tín hiệu Pasco xin thay bằng "expects" (trông đợi), vì từ ấy có trong bảng từ vựng của cờ hiệu, còn "confides" thì phải đánh vần. Nelson đồng ý. Bản tin cần mười hai lượt kéo cờ, tám lượt cho những từ có sẵn và bốn lượt cho bốn chữ cái của "duty" (bổn phận). Bảng mã kiểu này cho mỗi từ một con số, từ nào không có số thì mỗi chữ cái tốn một lượt cờ.

*Nguồn: "Admiral Lord Nelson and his Navy", trang về tín hiệu "England expects", aboutnelson.co.uk.*

**Mười hai quả chuông.** Người kéo chuông ở Anh rung cả dàn chuông theo một thứ tự, rồi lại theo một thứ tự khác. Cuốn "Tintinnalogia" in năm 1671 có bảng cho biết có bao nhiêu thứ tự: 6 với ba quả chuông, 24 với bốn, 5040 với bảy và 479 001 600 với mười hai. Sách còn tính nếu mười hai người rung mỗi giờ 720 thứ tự, suốt ngày đêm, thì phải hơn bảy mươi lăm năm mới hết. Những con số trong bảng chính là các giai thừa.

*Nguồn: Tintinnalogia, or, the Art of Ringing, London 1671, Project Gutenberg, sách số 18567.*
