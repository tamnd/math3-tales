---
title: Thong thả hay vội vàng
form: 2
quote: "Cả nhà tôi khởi hành từ mùa xuân. Xin đừng ai hỏi bao giờ thì tới nữa."
by: "Một con ốc sên, đang ở giữa nửa vòng"
---

Con ngỗng chẳng có thù oán gì riêng với Oliver. Ngỗng ở ngay chân cột giữa sườn núi, và hễ ai từ chuồng gà bước ra là ngỗng đuổi, bắt đầu từ người chạy nhanh nhất.

Chuồng gà nằm ở chong chóng $(1;\ 0)$, còn bếp của bác đọc chong chóng ở $(-1;\ 0)$. Nối hai nơi là một lối mòn đi nửa vòng quanh cột, lúc nào cũng cách cột một trăm mét, vì chẳng ai muốn lại gần ngỗng hơn thế. Sáng hôm ấy có mười hai quả trứng phải đem về bếp. Alice đặt mười quả vào tạp dề rồi bước đi sao cho không quả nào chạm quả nào. Oliver cầm mỗi tay một quả, nhìn thấy ngỗng, và chạy.

Gió là gió tròn $(-y;\ x)$, đẩy cả hai đi dọc theo lối mòn. Giáo sư Abel ngồi trên bậc cửa nhà mình, tức là một cánh cửa không có nhà, và ông tin chắc rằng ai ở trong gió lâu hơn thì được gió cho nhiều hơn. Oliver thì cho rằng phần nhiều phải thuộc về cậu, vì cậu chạy nhanh đến thế cơ mà.

Ai được gió cho nhiều hơn, người đi thong thả hay người chạy vội?

## Sáu khúc đường và hai chiếc đồng hồ

Bác đọc chong chóng chia nửa vòng tròn thành sáu khúc bằng nhau. Bán kính là 1, tính theo trăm mét, nên cả lối mòn dài $\pi$, khoảng $3{,}14$, và mỗi khúc dài $\frac\pi6$, khoảng $0{,}52$. Cách cột 1 thì mũi tên gió dài 1 và nằm dọc theo lối đi. Vậy khúc nào bác cũng ghi vào sổ $1\cdot0{,}52$.

Rồi bác xem đồng hồ. Alice đi đều, mỗi phút 25 mét. Oliver lúc đầu chạy chậm, vì người ta cần một lúc mới tin là có ngỗng đuổi mình thật. Sau đó cậu chạy mỗi lúc một nhanh.

| Khúc | Alice, phút | Oliver, phút | Gió cho |
|---:|---:|---:|---:|
| 1 | 2,09 | 0,72 | 0,52 |
| 2 | 2,09 | 0,30 | 0,52 |
| 3 | 2,09 | 0,23 | 0,52 |
| 4 | 2,09 | 0,19 | 0,52 |
| 5 | 2,09 | 0,17 | 0,52 |
| 6 | 2,09 | 0,15 | 0,52 |
| cả đường | 12,57 | 1,77 | 3,14 |

![Hình 1. Lối mòn chia sáu khúc bằng nhau. Mũi tên xanh là gió, vẽ bằng một phần ba độ dài thật. Ngỗng ở chân cột.](figs/01-vi.svg)

Các số đều làm tròn, nên cộng một cột có thể lệch với tổng 0,01 hay 0,02. Cột cuối chỉ có một số, dùng chung cho cả hai bạn. Muốn tính tổng, ta cần biết gió ở chỗ ấy và bước đi ở chỗ ấy, mà trong bước đi chẳng có chiếc đồng hồ nào.

Nhưng giáo sư cũng đúng một điều: Alice ở trong gió lâu hơn thật. Vậy những phút dư ra của cô đi đâu mất? Hãy xem khúc cuối. Oliver chạy hết khúc ấy trong $0{,}154$ phút, tốc độ khoảng $3{,}4$, và $0{,}154\cdot3{,}4$ là khoảng $0{,}52$. Alice đi mất $2{,}09$ phút, tốc độ $0{,}25$, và $2{,}09\cdot0{,}25$ cũng khoảng $0{,}52$. Ai đi chậm thì được gió đẩy nhiều phút hơn, nhưng mỗi phút chỉ được đẩy trên một quãng ngắn hơn. Hai điều ấy bù nhau vừa khít, vì thời gian nhân tốc độ chính là quãng đường.

Giả sử giữa đường Alice còn đứng lại một phút để đếm trứng. Gió vẫn đẩy vào lưng cô suốt phút ấy. Nhưng bước đi trong phút ấy bằng 0, nên số ghi vào sổ cũng bằng 0.

![Hình 2. Mỗi phút gió cho bao nhiêu. Của Alice: thấp và dài. Của Oliver: hình tam giác ngắn và cao. Hai diện tích đều là π.](figs/02-vi.svg)

::: {.verse}
**Ốc sên và ngỗng**

| Ốc sên mất cả mùa xuân,
| Ngỗng già chạy vội một lần là qua.
| Gió chia đều cả hai nhà,
| Sổ ghi con số, chẳng tra hỏi giờ.
:::

## Cùng một đường, đồng hồ khác

Nói bằng công thức thì điều ấy đúng cả với những ngọn gió khác, những con đường khác. Ta đo lối mòn bằng quãng đã đi $t$, từ 0 đến $\pi$. Khi đó chỗ đang đứng là $\mathbf r(t)=(\cos t;\ \sin t)$, vận tốc là $(-\sin t;\ \cos t)$, trùng với mũi tên gió ở đó. Tích vô hướng là $\sin^2t+\cos^2t=1$, và tích phân từ 0 đến $\pi$ là $\pi$.

Oliver có đồng hồ riêng. Sau $u$ phút cậu đi được quãng $t=u^2$: sau một phút là 1, sau $\sqrt\pi\approx1{,}77$ phút là $\pi$. Vậy đường đi của cậu là $(\cos u^2;\ \sin u^2)$. Theo quy tắc đạo hàm của hàm hợp ở N1, vận tốc của cậu bằng vận tốc cũ nhân với $2u$, tức là nhân với tốc độ tăng của $t$. Tích trở thành $1\cdot2u$, và

$$\int_0^{\sqrt\pi}2u\,du=\left(\sqrt\pi\right)^2=\pi.$$

Với Alice thì $t=\frac u4$. Thừa số của cô là $\frac14$, thời gian là $4\pi$, và $\frac14\cdot4\pi=\pi$.

Nói chung, một chiếc đồng hồ mới là một hàm số $t=\varphi(u)$, chữ $\varphi$ đọc là "phi". Khi đồng hồ mới chỉ $u$ thì đồng hồ cũ chỉ $\varphi(u)$. Gọi $g(t)$ là tích của gió và vận tốc theo đồng hồ cũ. Theo đồng hồ mới, vận tốc được nhân thêm $\varphi'(u)$, nên phải cộng các phần $g(\varphi(u))\,\varphi'(u)\,du$. Đó chính là thứ mà N1 xử lý bằng phép đổi biến $t=\varphi(u)$, $dt=\varphi'(u)\,du$, và kết quả là tích phân của $g(t)\,dt$. Về ngọn gió, ta chỉ cần biết là gió liên tục. Vậy lập luận này dùng được cho mọi ngọn gió như thế và mọi con đường trơn, miễn là tốc độ của đồng hồ mới cũng thay đổi liên tục.

Đi theo một đồng hồ khác gọi là **đổi tham số** của đường đi. Con đường vẫn là con đường cũ, chỉ có giờ ghi dọc đường là khác.

## Đi rồi quay lại

Sáng hôm sau, ở khúc thứ tư, Oliver bị tuột một chiếc giày. Cậu chạy ngược về đầu khúc, giật chiếc giày khỏi mỏ ngỗng, rồi lại chạy tới. Thế là cậu đi qua khúc ấy ba lần. Lúc quay lại, bước chân của cậu ngược gió, và sổ ghi $-0{,}52$. Gộp lại là $0{,}52-0{,}52+0{,}52=0{,}52$, và tổng của cậu vẫn là $\pi$.

Khi đi một con đường từ cuối về đầu, mỗi bước đều quay ngược lại, còn gió ở mỗi chỗ vẫn như cũ. Vậy mỗi tích đổi dấu, và tổng cũng đổi dấu. Trong công thức, đồng hồ mới chạy lùi, mà tích phân đổi hai cận cho nhau thì đổi dấu. Khi Alice mang chiếc tạp dề không trở lại chuồng gà theo lối cũ, bác ghi vào sổ $-\pi$.

![Hình 3. Cùng một nửa vòng tròn, đi theo hai hướng. Bên trái bước đi (cam) xuôi theo gió (xanh). Bên phải bước đi ngược gió.](figs/03-vi.svg)

Hàng rào ở câu chuyện trước thì khác. Mỗi khúc rào được tính theo độ dài, mà độ dài thì không quay ngược được. Sơn từ trái sang phải hay từ phải sang trái cũng tốn chừng ấy sơn.

| Thay đổi cái gì | $\int F\cdot d\mathbf r$, gió | $\int f\,ds$, hàng rào |
|---|---|---|
| Tốc độ | giữ nguyên | giữ nguyên |
| Đứng nghỉ giữa đường | thêm 0 | thêm 0 |
| Hướng đi | đổi dấu | giữ nguyên |
| Một khúc đi tới, đi lui, đi tới | tính một lần | tính ba lần |

## Nét vẽ trên bản đồ không nói hết

Vậy có thể bỏ đồng hồ đi mà chỉ giữ nét vẽ trên bản đồ không? Chưa đủ. Phải có thêm một mũi tên chỉ hướng, và phải biết nét ấy được đi mấy lần. Đi một vòng quanh cột, cách cột 1, gió cho $2\pi$, đi hai vòng gió cho $4\pi$. Trên bản đồ cả hai chuyến đều là một đường tròn. Nhưng đó là hai chuyến đi khác nhau, và không đồng hồ nào biến chuyến này thành chuyến kia được.

Với một chuyến đi vòng rồi về chỗ cũ, ta không cần nói bắt đầu từ đâu. Lấy hình vuông có các đỉnh $(0;\ 0)$, $(1;\ 0)$, $(1;\ 1)$, $(0;\ 1)$, đi ngược chiều kim đồng hồ.

| Cạnh | Gió trên cạnh | Bước đi | Gió cho |
|---|---|---|---:|
| về đông, $y=0$ | $(0;\ x)$ | $(1;\ 0)$ | 0 |
| về bắc, $x=1$ | $(-y;\ 1)$ | $(0;\ 1)$ | 1 |
| về tây, $y=1$ | $(-1;\ x)$ | $(-1;\ 0)$ | 1 |
| về nam, $x=0$ | $(-y;\ 0)$ | $(0;\ -1)$ | 0 |

Ai bắt đầu từ đỉnh khác thì vẫn cộng bốn số ấy, chỉ đổi thứ tự, và tổng vẫn là 2. Đường đi mà điểm cuối trùng điểm đầu gọi là đường **khép kín**, hay đường đóng. Với đường như thế người ta viết $\oint F\cdot d\mathbf r$, có một vòng tròn nhỏ trên dấu tích phân.

![Hình 4. Trái: hình vuông và phần gió cho trên mỗi cạnh. Phải: hai vòng đi từ cùng một chỗ, vẽ tách ra một chút. Trên bản đồ thật, chúng là một đường tròn.](figs/04-vi.svg)

Chiều tối, gió yếu dần. Gió vẫn thổi vòng quanh cột, nhưng đến phút thứ $u$ chỉ còn $1-\frac u4$ sức ban đầu, và sau bốn phút thì lặng hẳn. Hai bạn đi lại lần nữa, y như buổi sáng. Oliver được

$$\int_0^{\sqrt\pi}2u\left(1-\tfrac u4\right)du\approx2{,}21,$$

còn Alice mới đi được 100 mét thì gió đã lặng. Cô được $\frac14\cdot2=0{,}5$, vì tích phân của $1-\frac u4$ từ 0 đến 4 là 2. Lần này thì đồng hồ có ảnh hưởng. Quy tắc của ta đòi mỗi chỗ có một mũi tên cố định, mà gió chiều thì mỗi lúc một mũi tên khác.

![Hình 5. Buổi chiều tối. Nét nhạt là phần mỗi người được trong mỗi phút nếu gió vẫn như buổi sáng. Phần tô màu là phần nhận được khi gió yếu dần.](figs/05-vi.svg)

Còn một thứ nữa bác không ghi vào sổ. Người chạy tự tạo ra một luồng gió táp vào mặt mình, chạy càng nhanh thì gió ấy càng mạnh. Ngọn gió đó phụ thuộc vào tốc độ, nên không thuộc về cuốn sổ này.

## Con đường đã đi

![Hình 6. Tổng nhớ những gì và quên những gì.](figs/06-vi.svg)

Trong bếp, trứng được đem ra đếm. Mười quả của Alice còn nguyên. Hai quả của Oliver về trước đến hơn mười phút, và một quả vẫn còn dùng được.

::: {.verse}
**Nét mực trên bản đồ**

| Nét mực đen trên giấy
| Chỉ rõ lối người qua.
| Đi một hay hai bận,
| Nhìn nét chẳng nhận ra.
|
| Vẽ mũi tên chỉ hướng,
| Đếm số vòng mà ghi.
| Nếu gió không đổi tính,
| Đồng hồ cứ cất đi.
:::

Vậy là tổng đã quên đồng hồ. Nhưng tổng vẫn nhớ đường: ở câu chuyện trước, đường thẳng được $\frac56$, đường cong được $\frac{13}{15}$. Liệu có ngọn gió nào quên luôn cả đường đi, chỉ hỏi bắt đầu ở đâu và dừng ở đâu không?

## Bí mật toán học

> **Đồng hồ mới.** Cho $\mathbf r:[a;\ b]\to\mathbb R^n$ là đường đi trơn từng khúc, và $\varphi$ là ánh xạ từ $[c;\ d]$ lên cả đoạn $[a;\ b]$, có đạo hàm liên tục. Giả sử ở đâu cũng có $\varphi'\ge0$, hoặc ở đâu cũng có $\varphi'\le0$. Khi đó đường $\mathbf q(u)=\mathbf r(\varphi(u))$ gọi là một tham số hóa khác của $\mathbf r$, thu được bằng phép đổi tham số $\varphi$.
>
> **Định lý.** Cho $F$ và $f$ liên tục trên một tập mở chứa đường đi. Nếu $\varphi'\ge0$ thì $\int F\cdot d\mathbf r$ dọc theo $\mathbf q$ bằng $\int F\cdot d\mathbf r$ dọc theo $\mathbf r$. Nếu $\varphi'\le0$ thì giá trị đổi dấu. Còn $\int f\,ds$ thì trong cả hai trường hợp đều giữ nguyên.
>
> **Lý do.** Trên mỗi khúc trơn, $\mathbf q'(u)=\mathbf r'(\varphi(u))\,\varphi'(u)$. Đặt $g(t)=F(\mathbf r(t))\cdot\mathbf r'(t)$, phép đổi biến cho $\int_c^dg(\varphi(u))\,\varphi'(u)\,du=\int_{\varphi(c)}^{\varphi(d)}g(t)\,dt$.

Nếu $\varphi'\ge0$, đồng hồ $\varphi$ chạy từ $a$ đến $b$. Nếu $\varphi'\le0$, đồng hồ chạy từ $b$ về $a$, và việc đổi hai cận cho ta dấu trừ. Với hàng rào, thừa số là $|\varphi'(u)|$, vì độ dài không có dấu, nên dấu trừ mất đi. Đạo hàm $\varphi'$ được phép bằng 0 ở vài thời điểm, như đồng hồ $u^2$ của Oliver có đạo hàm 0 lúc xuất phát. Nó cũng được phép bằng 0 suốt một lúc, và đó là lúc đứng nghỉ. Nhiều cuốn sách đòi $\varphi'$ không bao giờ bằng 0, vì khi ấy còn đổi ngược được từ đồng hồ mới về đồng hồ cũ. Riêng việc tính tổng thì không cần thế. Chuyến đi có lúc đi tới đi lui thì không phải là đổi tham số. Gặp chuyến như vậy, ta cắt ra từng khúc rồi cộng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đồng hồ khác, tổng như cũ | Mười quả trứng và một con ngỗng | Chọn cách viết đường đi thuận tiện nhất |
| Thời gian nhân tốc độ | 2,09 phút với 0,25, hoặc 0,154 phút với 3,4 | Hiểu vì sao đồng hồ tự khử đi |
| Đi ngược thì đổi dấu | Chiếc giày trong mỏ ngỗng | Bỏ bớt những khúc đi rồi quay lại |
| Số vòng | $2\pi$ và $4\pi$ trên một đường tròn | Đừng chỉ tin nét vẽ |
| $\oint$ | Hình vuông, bắt đầu từ đỉnh nào cũng được | Chuyến đi khép kín, không có chỗ thứ nhất |
| Gió đổi theo giờ | Buổi chiều tối | Biết quy tắc dừng ở đâu |

## Thử nghĩ xem

1. Trong ngọn gió $(y^2;\ x)$, đường thẳng từ $(0;\ 0)$ đến $(1;\ 1)$ được $\frac56$. Đi thẳng từ $(1;\ 1)$ về $(0;\ 0)$ với tốc độ gấp đôi thì được bao nhiêu?
2. Có người đi nửa vòng tròn từ $(1;\ 0)$ đến $(-1;\ 0)$, rồi quay về theo đúng nửa vòng ấy. Trong ngọn gió tròn, người ấy được bao nhiêu? Nếu cả hai lượt đều sơn một hàng rào cao 1 thì diện tích phải sơn là bao nhiêu?
3. Đi hình vuông trong bảng theo chiều kim đồng hồ. Bốn số là những số nào, và tổng bằng mấy?

::: {.answers}
**Lời giải.** 1. Được $-\frac56$. Đổi hướng thì đổi dấu, còn tốc độ không làm thay đổi gì. 2. Người ấy được $\pi-\pi=0$. Mỗi lượt sơn diện tích $\pi$, nên cả hai lượt là $2\pi$. 3. Cạnh nào cũng đi ngược lại, nên bốn số là $0$, $-1$, $-1$, $0$, và tổng là $-2$.
:::

## Ghi chú lịch sử

**Sức một con ngựa.** Cuốn sổ trong câu chuyện này không hỏi mất bao lâu. Người mua máy thì lại hỏi đúng chuyện đó. James Watt muốn nói máy hơi nước của mình làm việc nhanh đến đâu, nên ông cần một số đo công trong một đơn vị thời gian. Ông làm thí nghiệm với những con ngựa kéo khỏe mạnh, rồi chọn một đơn vị đến nay vẫn gọi là mã lực: nâng 33 000 pound lên cao một foot trong một phút. Ông biết mức ấy cao hơn sức một con ngựa trung bình làm được suốt cả ngày. Tính theo đơn vị của ngành điện thì đó là 746 watt. Đo theo lối này, Oliver hơn Alice rất xa, tuy hai bạn cùng được một số $\pi$.

*Nguồn: mục "Horse-power", Encyclopaedia Britannica, bản in lần thứ 11, 1911.*
