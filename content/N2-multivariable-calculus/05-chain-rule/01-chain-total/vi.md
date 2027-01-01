---
title: Cái lạnh đứng yên, cabin đi tới
form: 2
quote: "Xin quý khách đừng quát ngọn núi. Ngọn núi vẫn ở nguyên chỗ cũ."
by: "Tấm biển trong cabin số 2"
---

Chiều hôm ấy, trên núi không có chỗ nào lạnh thêm, vậy mà ngồi cáp treo mới được một phút rưỡi, Oliver đã phải mặc chiếc áo len thứ hai.

Cậu ngồi ghế trước trong cabin cáp treo số 1, cùng với cô bé Alice và giáo sư Abel. Dọc đường cáp có những cột trụ, cột nào cũng treo một nhiệt kế. Bác giữ cáp, chủ của hai cabin, một chiếc đồng hồ và không biết bao nhiêu là nhiệt kế, đã chép các số ấy vào sổ từ trưa. Đến chiều tối, không số nào thay đổi. Nhưng ở cửa sổ cabin cũng có một nhiệt kế, và số chỉ của cái này cứ giảm dần. Bác giữ cáp muốn biết mỗi phút nó giảm mấy độ, vì hễ giảm đến 2 độ một phút là bác phải phát chăn cho khách.

Chẳng nơi nào lạnh đi, sao người đi đường lại thấy lạnh dần?

![Hình 1. Số trên các cột không đổi, còn cabin đi từ số này sang số khác.](figs/01-vi.svg)

## Hai cỗ máy nối nhau

Bác giữ cáp trải tấm bản đồ ra. Ga dưới nằm ở $(0;\ 0)$. Trong mỗi cặp số, số thứ nhất là quãng đường về phía đông, số thứ hai là quãng đường về phía bắc, đơn vị là 100 mét. Góc đông bắc có một dòng sông băng, nên càng đi về phía đông và phía bắc thì càng lạnh. Từ các nhiệt kế của mình, bác đã tìm ra quy luật: tại chỗ $(x;\ y)$, nhiệt độ là $12-\frac{1}{10}xy$ độ.

Động cơ cũng có quy luật riêng. Sau $t$ phút, cabin ở chỗ $(2t;\ 3t^2)$. Về phía đông cabin đi đều, về phía bắc thì mỗi lúc một nhanh. Trên bản đồ, sợi cáp này uốn cong, điều ít thấy ở cáp treo.

| Phút $t$ | Chỗ của cabin | Nhiệt độ ở chỗ ấy |
|---:|---|---:|
| 0 | $(0;\ 0)$ | 12 |
| 0,5 | $(1;\ 0{,}75)$ | 11,925 |
| 1 | $(2;\ 3)$ | 11,4 |
| 1,5 | $(3;\ 6{,}75)$ | 9,975 |

Thế là có hai cỗ máy nối nhau. Đưa thời gian vào máy thứ nhất, ta nhận được một chỗ trên bản đồ. Đưa chỗ ấy vào máy thứ hai, ta nhận được nhiệt độ. Nhiệt kế ở cửa sổ chỉ biết cabin đang ở đâu, chứ không biết mấy giờ.

![Hình 2. Bản đồ. Dọc theo mỗi đường màu xám, nơi nào cũng lạnh như nhau. Các chấm là cabin sau 0; 0,5; 1 và 1,5 phút.](figs/02-vi.svg)

## Phút, mét và độ

Ta hãy dừng ở cuối phút thứ nhất, khi cabin ở $(2;\ 3)$. Tại đây ta đọc được hai thứ.

Bản đồ cho biết cái lạnh tăng nhanh đến đâu, tức là độ dốc của nhiệt độ tại đây. Đi 100 mét về phía đông thì $x$ thêm 1, và nhiệt độ giảm $\frac1{10}\cdot3=0{,}3$ độ. Đi 100 mét về phía bắc thì $y$ thêm 1, và nhiệt độ giảm $\frac1{10}\cdot2=0{,}2$ độ. Còn động cơ cho biết tốc độ lúc này: mỗi phút 200 mét về phía đông và 600 mét về phía bắc. Số 600 là nhờ $3t^2$ tăng với tốc độ $6t$.

Oliver tính xong trước tiên. Cậu cộng hai độ dốc, $0{,}3+0{,}2=0{,}5$, rồi hỏi tốc độ của cả cabin, chừng 630 mét một phút, và đem nhân với nhau. Kết quả là 3,2 độ một phút, thế là cậu đòi phát chăn ngay.

Nhưng cậu đã tính mỗi mét đến hai lần. Con số 0,3 chỉ dành cho những mét đi về phía đông, mà mỗi phút cabin chỉ đi được 200 mét như thế. Con số 0,2 dành cho những mét đi về phía bắc. Phải xét riêng từng hướng:

| Đường | Trăm mét mỗi phút | Độ trên mỗi trăm mét | Độ mỗi phút |
|---|---:|---:|---:|
| qua phía đông | 2 | $-0{,}3$ | $-0{,}6$ |
| qua phía bắc | 6 | $-0{,}2$ | $-1{,}2$ |
| cả hai đường | | | $-1{,}8$ |

Trên cùng một đường thì nhân: mỗi phút bấy nhiêu trăm mét, mỗi trăm mét bấy nhiêu độ. Còn các đường thì cộng lại, vì đường nào cũng lấy đi của nhiệt kế một ít. Tại đây, lúc này, nhiệt độ giảm 1,8 độ mỗi phút, nên chưa ai được phát chăn.

![Hình 3. Từ đồng hồ đến nhiệt kế có hai đường. Nhân dọc theo từng đường, rồi cộng lại.](figs/03-vi.svg)

Đó là **quy tắc đạo hàm của hàm hợp**: với mỗi hướng, lấy độ dốc tại chỗ đang đứng nhân với tốc độ theo hướng ấy, rồi cộng các tích lại. Người ta còn gọi đó là quy tắc dây chuyền.

::: {.verse}
**Người ngồi phía trước**

| Cột treo nhiệt kế đứng yên,
| Bao nhiêu độ vẫn còn nguyên như đầu.
| Mà sao mũi đã đổi màu?
| Ai mang hơi ấm đi đâu mất rồi?
| Thưa rằng: cái lạnh chẳng dời,
| Chính ta đi tới tận nơi đấy mà.
:::

## Hai mũi tên

Hai độ dốc ghép lại thành một mũi tên trên bản đồ, gọi là gradient (Chương 4). Tại $(2;\ 3)$, mũi tên ấy là $(-0{,}3;\ -0{,}2)$, chỉ về hướng ấm lên nhanh nhất, tức là về phía thung lũng. Hai tốc độ cũng ghép lại thành một mũi tên, là vận tốc $(2;\ 6)$. Việc ta vừa làm trong bảng chính là tính tích vô hướng của hai mũi tên: số thứ nhất nhân số thứ nhất, số thứ hai nhân số thứ hai, rồi cộng lại.

$$(-0{,}3;\ -0{,}2)\cdot(2;\ 6)=-0{,}6-1{,}2=-1{,}8$$

Hình ảnh của tích ấy đã có trong tập Đại số tuyến tính (A1, Chương 10): độ dài của một mũi tên nhân với độ dài cái bóng mà mũi tên kia in lên đường thẳng chứa nó. Bóng đổ về hướng ngược lại thì tích mang dấu trừ. Ở đây đúng là như thế: gradient chỉ về thung lũng, cabin đi về phía sông băng, nên bóng của vận tốc đổ ngược. Nếu cabin quay về với vận tốc $(-2;\ -6)$ thì bóng đổ xuôi, và mỗi phút lại ấm thêm 1,8 độ.

Lát sau, cabin số 2 chạy trên một sợi cáp khác cũng đi ngang chỗ ấy, với vận tốc $(2;\ -3)$. Số trên nhiệt kế của cabin này không nhúc nhích, vì $(-0{,}3)\cdot2+(-0{,}2)\cdot(-3)=-0{,}6+0{,}6=0$. Đúng lúc ấy cabin đang đi dọc theo một đường mà chỗ nào cũng lạnh như nhau.

![Hình 4. Điểm (2; 3) với gradient và vận tốc của hai cabin. Gradient được vẽ dài gấp mười lần. Vận tốc của cabin 2 tiếp xúc với đường 11,4 độ.](figs/04-vi.svg)

## Những sai số nhỏ biến đi đâu?

Con số $-1{,}8$ chỉ nói về một thời điểm. Nửa phút sau, cabin đã nhanh hơn và độ dốc cũng khác. Vậy lấy thời gian nhân với $-1{,}8$ thì đúng được đến đâu? Bác giữ cáp đem so với số thật.

| Đi thêm sau phút thứ 1 | Thay đổi thật | Thời gian nhân $-1{,}8$ | Sai số |
|---:|---:|---:|---:|
| 0,5 | $-1{,}425$ | $-0{,}9$ | $-0{,}525$ |
| 0,1 | $-0{,}1986$ | $-0{,}18$ | $-0{,}0186$ |
| 0,01 | $-0{,}0181806$ | $-0{,}018$ | $-0{,}0001806$ |

Sai số cuối cùng chưa bằng hai phần trăm của khoảng thời gian 0,01. Điều đáng kể nằm ở đó: đem sai số chia cho khoảng thời gian, kết quả vẫn nhỏ dần về 0. Vì sao lại thế?

Alice tách sai số cuối cùng ra xem. Trong 0,01 phút, đáng lẽ động cơ đưa cabin đi $0{,}06$ về phía bắc. Thực ra nó đưa cabin đi $3\cdot1{,}01^2-3=0{,}0603$. Đó là sai số của máy thứ nhất. Máy thứ hai cũng có sai số của mình, vì độ dốc thay đổi chút ít dọc đường.

| Sai số của | Vì sao có | Số độ mất thêm |
|---|---|---:|
| động cơ | đi quá $0{,}0003$ về phía bắc, nhân với độ dốc $0{,}2$ | $0{,}00006$ |
| ngọn núi | $\frac1{10}$ nhân cả hai quãng đi, $\frac1{10}\cdot0{,}02\cdot0{,}0603$ | $0{,}0001206$ |
| cộng lại | | $0{,}0001806$ |

Với các máy khác cũng vậy. Sai số của máy thứ nhất nhỏ so với khoảng thời gian, và độ dốc của máy thứ hai chỉ nhân sai số ấy với một số cố định. Sai số của máy thứ hai nhỏ so với quãng đường cabin đi: ở đây là $0{,}00012$ cho một quãng đường chừng $0{,}064$. Mà quãng đường ấy cũng không lớn hơn khoảng thời gian là bao, ở đây chừng 6,4 lần. Vậy cả hai sai số đều nhỏ so với khoảng thời gian.

Có một điều kiện. Tại chỗ của cabin, phải có một tấm ván phẳng áp sát mặt đồ thị của nhiệt độ theo mọi hướng cùng một lúc, với sai số nhỏ so với khoảng cách. Ở Chương 4, "khả vi" có nghĩa là như thế.

## Mạch nước nơi hai độ dốc chưa đủ

Trên bãi cỏ phía trên đường cáp có một mạch nước, và ta tính vị trí từ đó. Đi thẳng về phía đông, phía tây, phía nam hay phía bắc, nơi nào cũng 12 độ. Vậy hai độ dốc tại mạch nước đều bằng 0, và Oliver kết luận: từ đây đi về hướng nào cũng chẳng mất độ nào.

Alice đi về hướng đông bắc, sang đông bao nhiêu thì lên bắc bấy nhiêu, và đọc nhiệt kế của mình.

| Chỗ | $(0;\ 0)$ | $(0{,}01;\ 0{,}01)$ | $(0{,}1;\ 0{,}1)$ | $(1;\ 1)$ |
|---|---:|---:|---:|---:|
| Nhiệt độ | 12 | 11,995 | 11,95 | 11,5 |

Ở $(t;\ t)$ trời lạnh hơn $\frac t2$ độ. Vừa rời mạch nước là đã lạnh đi, với tốc độ $\frac12$, trong khi quy tắc hai đường cho $0\cdot1+0\cdot1=0$. (Công thức của bãi cỏ lạ lùng này là $12-\frac{x^2y}{x^2+y^2}$, riêng tại mạch nước là 12.) Tại mạch nước không có tấm ván phẳng nào áp sát được, nên quy tắc thiếu mất điều kiện của mình. Hai độ dốc bằng 0 thì tấm ván phải nằm ngang, mà ở $(t;\ t)$ tấm ván ấy sai mất $\frac t2$, không hề nhỏ so với khoảng cách. Hai độ dốc chỉ nói về hai hướng. Muốn suy ra các hướng khác thì nhiệt độ phải khả vi tại đó.

![Hình 5. Bên trái là ba đường đi từ mạch nước. Bên phải là số chỉ của nhiệt kế tại các chỗ trên mỗi đường: hai đường giữ 12 độ, đường ở giữa giảm ngay từ bước đầu.](figs/05-vi.svg)

## Bác giữ cáp dùng vào việc gì

Từ đó bác giữ cáp không cần đi theo cabin để đo nữa. Bác có một danh sách độ dốc, đó là chuyện của ngọn núi, và một danh sách tốc độ, đó là chuyện của động cơ. Thay động cơ mới thì bác chỉ phải chép lại danh sách thứ hai.

Còn Oliver phát hiện mình vừa được tặng lại một quy tắc cũ. Khi cả hai thừa số cùng thay đổi, tích $xy$ tăng nhanh đến đâu? Phép nhân cũng là một cỗ máy. Độ dốc của tích theo $x$ là $y$, theo $y$ là $x$. Vậy tốc độ của tích bằng $y$ nhân tốc độ của $x$, cộng với $x$ nhân tốc độ của $y$. Ở phút thứ 1, đó là $3\cdot2+2\cdot6=18$. Đây chính là quy tắc đạo hàm của tích với một biến. Nó cũng là tổng trong bảng lúc nãy, vì nhiệt độ là $12-\frac1{10}xy$, và một phần mười của 18 là 1,8.

## Con đường đã đi

![Hình 6. Các bước của câu chuyện, và hai chỗ phải cẩn thận.](figs/06-vi.svg)

::: {.verse}
**Giá của một phút**

| Mỗi phút đi mấy mét?
| Mỗi mét lạnh bao nhiêu?
| Hai số đem nhân lại
| Là lạnh theo một chiều.
|
| Còn hướng đông, hướng bắc,
| Hai đường cộng với nhau.
| Dốc thì đo chỗ đứng,
| Đừng lấy chỗ ban đầu.
:::

Lên đến ga trên, bác giữ cáp mở khóa gian nhà máy. Trong ấy có một cỗ máy không chạy theo đồng hồ mà có hai tay quay, và mỗi tay quay đều làm quay tất cả các bánh xe. Từ một tay quay đến mặt số cuối cùng bây giờ có bao nhiêu đường, và ai đếm cho xuể?

## Bí mật toán học

> **Quy tắc đạo hàm của hàm hợp, dọc theo một đường.** Nếu đường $\gamma$ khả vi tại $t$ và hàm $g$ khả vi tại điểm $\gamma(t)$ thì
> $$(g\circ\gamma)'(t)=\nabla g(\gamma(t))\cdot\gamma'(t).$$
>
> **Quy tắc đạo hàm của hàm hợp, dạng toàn phần.** Nếu $f$ khả vi tại $\mathbf a$ và $g$ khả vi tại $f(\mathbf a)$ thì $g\circ f$ khả vi tại $\mathbf a$, và
> $$D(g\circ f)(\mathbf a)=Dg(f(\mathbf a))\circ Df(\mathbf a).$$
>
> **Điều kiện.** Chỉ có các đạo hàm riêng của $g$ thì chưa đủ.

Dấu $\circ$ đọc từ phải sang trái: $g\circ f$ nghĩa là làm $f$ trước, rồi đến $g$. Trong câu chuyện, $\gamma(t)=(2t;\ 3t^2)$ là cabin, còn $g$ là nhiệt độ. Ký hiệu $\nabla g$ là gradient, tức mũi tên ghép từ hai độ dốc. Chữ $D$ chỉ đạo hàm toàn phần, tức cỗ máy tuyến tính ứng với tấm ván phẳng tại một điểm. Vậy dòng thứ hai nói: tấm ván của cả chuỗi là tấm ván của máy thứ nhất rồi đến tấm ván của máy thứ hai, và tấm ván thứ hai phải lấy tại chỗ mà máy thứ nhất đã đưa ta đến. Ở câu chuyện sau, những tấm ván ấy thành các bảng số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm hợp | Nhiệt kế chỉ biết cabin ở đâu, không biết mấy giờ | Biết máy nào làm trước |
| Nhân dọc mỗi đường, cộng các đường | $-0{,}6$ qua phía đông, $-1{,}2$ qua phía bắc | Tính tốc độ thay đổi cho người đang đi |
| Gradient nhân vận tốc | Cabin 2 đi dọc đường lạnh như nhau | Biết khi nào không có gì thay đổi |
| Hai sai số nhỏ | $0{,}00006$ và $0{,}0001206$ | Hiểu vì sao quy tắc đúng tại một thời điểm |
| Phải khả vi, hai độ dốc chưa đủ | Alice đi về hướng đông bắc từ mạch nước | Biết khi nào được dùng quy tắc |

## Thử nghĩ xem

1. Sau nửa phút cabin ở đâu, và ở đó nhiệt kế giảm nhanh đến đâu?
2. Động cơ dừng ở phút thứ 1, cabin treo tại $(2;\ 3)$. Quy tắc nói gì, và nói có đúng không?
3. Một người lấy độ dốc tại $(0;\ 0)$, chỗ mình mua vé, rồi nhân với tốc độ của phút thứ 1. Người ấy được kết quả nào, và sai ở đâu?

::: {.answers}
**Lời giải.** 1. Cabin ở $(1;\ 0{,}75)$. Độ dốc ở đó là $-0{,}075$ và $-0{,}1$, tốc độ là $2$ và $6\cdot0{,}5=3$. Vậy nhiệt độ thay đổi $-0{,}15-0{,}3=-0{,}45$ độ mỗi phút. 2. Vận tốc là $(0;\ 0)$ nên kết quả là $0$. Kết quả ấy đúng, vì cabin đứng ở một chỗ mà nhiệt độ không đổi. 3. Tại $(0;\ 0)$ cả hai độ dốc đều bằng $0$, nên người ấy được $0$. Độ dốc phải lấy tại chỗ cabin đang ở, mà cabin thì đã rời phòng vé từ lâu.
:::

## Ghi chú lịch sử

**Dây chuyền của người buôn.** Trước khi có mặt trong sách giải tích, cái tên "quy tắc dây chuyền" đã là của giới buôn bán. Đó là quy tắc đổi từ đơn vị đo này sang đơn vị đo khác khi ở giữa có một đơn vị thứ ba. Sách Hà Lan cổ gọi là "Den Kettingh-Regel". Năm 1795, một cuốn sách tiếng Anh về buôn bán ghi ngay ở trang bìa "Chain Rule of Three", tức quy tắc tam suất nối thành dây chuyền, còn tác giả ký tên là một thương nhân già. Ông nhân lần lượt từng mắt xích, giống như bác giữ cáp nhân phút, mét và độ.

*Nguồn: Jeff Miller và các cộng tác viên, "Earliest Known Uses of Some of the Words of Mathematics (C)", mục "Chain rule", MacTutor History of Mathematics Archive.*

**Quy tắc cũ, tên mới.** Leibniz đã dùng quy tắc này trong một bản thảo năm 1676. Nhưng suốt một thời gian dài nó chỉ có những cái tên dài dòng, chẳng hạn "quy tắc lấy đạo hàm một hàm của một hàm". Từ tiếng Đức "Kettenregel" được tìm thấy trong một cuốn sách năm 1921 của Hermann Rothe, ở đó dùng cho ba hàm trở lên, rồi trong bài giảng năm 1927 của Richard Courant, dùng cho hai hàm. Sách của Courant được dịch sang tiếng Anh năm 1934. Có lẽ chính bản dịch này đã đưa cái tên "chain rule", tức "quy tắc dây chuyền", đến với người đọc tiếng Anh.

*Nguồn: Jeff Miller và các cộng tác viên, "Earliest Known Uses of Some of the Words of Mathematics (C)", mục "Chain rule", MacTutor History of Mathematics Archive.*
