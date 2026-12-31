---
title: Tiệc trà từ ba giờ đến bốn giờ
form: 2
quote: "Chúng tôi đã báo cho sông biết một giờ có sáu mươi phút. Sông không dừng lại để nghe."
by: "Trạm âu, trả lời một lá đơn"
---

Tiệc trà đã xong mà chưa ai uống được ngụm nào. Ông giữ sổ ghi vào biên bản: từ ba giờ đến bốn giờ, dùng trà, một tiếng. Giáo sư Abel đặt chiếc đồng hồ bỏ túi của mình lên bàn. Theo chiếc đồng hồ ấy, cả tiếng vừa rồi chỉ dài mười sáu phút. "Đồng hồ của tôi chưa phải lên dây bao giờ," ông giữ sổ nói với vẻ tự hào. "Con sông lo việc ấy." Dưới sàn nhà có một bánh xe ngâm trong nước, và bánh xe làm quay kim đồng hồ. Sông chảy vội thì đồng hồ cũng chạy vội. Oliver nhìn chiếc đồng hồ trên bàn, rồi nhìn chiếc trên tường.

Chiều nay bao nhiêu nước đã trôi qua, khi đến cả giờ cũng có giờ dài, giờ ngắn?

## Những chiếc kim vội vã

Sáng hôm ấy con sông lớn lại đẩy nước chảy ngược lên, như hôm mồng chín tháng Ba. Đến trưa thì nước đứng yên, rồi lại chảy xuôi, mỗi lúc một nhanh. Giữa trưa, cả hai đồng hồ cùng chỉ mười hai giờ. Một tiếng sau, tính theo đồng hồ bỏ túi, cả hai cùng chỉ một giờ. Nhưng lúc đồng hồ bỏ túi chỉ hai giờ thì đồng hồ trên tường đã chỉ bốn.

Suốt buổi chiều Alice ghi lại cả hai giờ. Khi đồng hồ bỏ túi đi được $t$ giờ sau buổi trưa thì đồng hồ tường chỉ $u=t^2$. Vậy giờ $u$ trên tường ứng với giờ $\sqrt u$ trên đồng hồ bỏ túi.

![Hình 1. Đồng hồ bỏ túi và đồng hồ tường vào năm thời điểm của buổi chiều.](figs/01-vi.svg)

| Giờ của đồng hồ tường | Bắt đầu, theo đồng hồ bỏ túi | Kết thúc, theo đồng hồ bỏ túi | Kéo dài |
|---|---:|---:|---:|
| 12 đến 1 | 0 | 1 | 60 phút |
| 1 đến 2 | 1 | 1,414 | 25 phút |
| 2 đến 3 | 1,414 | 1,732 | 19 phút |
| 3 đến 4 | 1,732 | 2 | 16 phút |

Chuyện tiệc trà thế là rõ. Nhưng ông giữ sổ còn ghi cả buổi chiều ấy vào sổ Nhanh, mà ông chỉ có mỗi chiếc đồng hồ của mình để ghi. Trang ấy viết: lúc đồng hồ chỉ $u$, lưu lượng là $1+u$, đơn vị là mười nghìn mét khối, *cho mỗi giờ của chiếc đồng hồ này*. (Giữa trưa thì công thức cho 1, dù nước đứng yên. Nhưng khi ấy đồng hồ cũng đứng yên, và một giờ của nó sẽ không bao giờ hết. Tính theo đồng hồ bỏ túi thì lưu lượng giữa trưa bằng 0, lát nữa ta sẽ thấy.) Phải làm gì tiếp thì truyện 11.3 đã nói. Ta cần trang tương ứng trong sổ Nhiều, tức là một nguyên hàm của lưu lượng này. Đó là $u+\frac{u^2}2$, và

$$\int_0^4(1+u)\,du=4+\frac{16}2=12$$

Từ mười hai giờ đến bốn giờ có 120 000 mét khối nước. Nhưng trạm âu dùng một chiếc đồng hồ bình thường, và họ muốn phép tính theo giờ bình thường.

Thay đồng hồ trong một tích phân gọi là phép **đổi biến**. Oliver thấy việc này dễ. "Chỗ nào trong trang viết $u$ thì em viết $t^2$. Còn buổi chiều thì kéo dài từ 0 đến 2." Cậu được $\int_0^2(1+t^2)\,dt=2+\frac83$, khoảng 4,67.

Mới thay cái đồng hồ mà mất quá nửa số nước ư? "Đây là giờ của ai?" giáo sư Abel hỏi, và chỉ vào lưu lượng.

## Kim đi được bao xa

Lưu lượng $1+t^2$ vẫn được tính cho mỗi giờ của đồng hồ tường. Thế mà Oliver lại nhân nó với giờ của đồng hồ bỏ túi. Vậy với mỗi nửa giờ của đồng hồ bỏ túi, ta phải xem trong lúc ấy kim trên tường đã đi được bao nhiêu.

| Theo đồng hồ bỏ túi | Đồng hồ tường đi từ, đến | Đi được | Lưu lượng ở giữa | Nước |
|---|---|---:|---:|---:|
| 0 đến 0,5 | 0 đến 0,25 | 0,25 | 1,125 | 0,281 |
| 0,5 đến 1 | 0,25 đến 1 | 0,75 | 1,625 | 1,219 |
| 1 đến 1,5 | 1 đến 2,25 | 1,25 | 2,625 | 3,281 |
| 1,5 đến 2 | 2,25 đến 4 | 1,75 | 4,125 | 7,219 |

Cột cuối có tổng là 12, đúng như trước. (Lưu lượng $1+u$ tăng đều, nên giá trị ở giữa mỗi đoạn đúng bằng trung bình của cả đoạn. Vì thế ở đây tổng bốn dải ra đúng, không phải chỉ gần đúng.)

![Hình 2. Giờ trên đồng hồ tường, vẽ theo giờ trên đồng hồ bỏ túi. Bốn bước bằng nhau ở dưới thành bốn bước không bằng nhau ở bên trái.](figs/02-vi.svg)

Trong một quãng ngắn $h$ kim đi được bao xa? Từ $t$ đến $t+h$, nó đi được $(t+h)^2-t^2=(2t+h)\cdot h$. Lúc một rưỡi, với $h=0{,}1$, đó là $3{,}1\cdot0{,}1$. Quãng càng ngắn thì thừa số ấy càng gần $2t$, mà $2t$ là độ dốc của $t^2$. Đó là tốc độ của đồng hồ tường: trong một giờ của đồng hồ bỏ túi, có chừng ấy giờ của nó trôi qua. Vậy tính cho mỗi giờ của đồng hồ bỏ túi, lưu lượng là $(1+t^2)\cdot2t$. Giữa trưa, khi $t=0$, nó bằng 0, đúng với chuyện nước đứng yên. Và

$$\int_0^2(1+t^2)\cdot2t\,dt=\int_0^4(1+u)\,du=12$$

![Hình 3. Cùng một buổi chiều, theo đồng hồ bỏ túi và theo đồng hồ tường. Các dải được cắt vào cùng những thời điểm, và một đơn vị diện tích ở hai bên được vẽ to bằng nhau. Vì thế hai dải mang cùng một số thì to bằng nhau.](figs/03-vi.svg)

::: {.verse}
**Chiếc đồng hồ bên sông**

| Bánh xe quay dưới sàn nhà,
| Sông mà chảy vội thì ta cũng già.
| Bốn giờ, trà vẫn chưa pha,
| Đồng hồ trong túi mới là hai thôi.
| Dải kia co dãn theo rồi,
| Nước sông cộng lại chẳng rơi giọt nào.
:::

## Một trang, đọc bằng hai đồng hồ

Cắt dải thì chỉ là tính thô, mà ta mới xem có một buổi chiều. Lý do chung cho mọi đồng hồ thì ngắn. Gọi $f$ là lưu lượng theo đồng hồ tường, $F$ là trang của nó trong sổ Nhiều, và $g(t)$ là giờ mà đồng hồ tường chỉ. Khi đó $F(g(t))$ vẫn là trang ấy, đọc bằng đồng hồ bỏ túi. Quy tắc đạo hàm của hàm hợp ở Chương 7 nói: lấy độ dốc của hàm ngoài, tính tại hàm trong, rồi nhân với độ dốc của hàm trong. Đó là $f(g(t))\cdot g'(t)$. Vậy theo truyện 11.3, tích phân của hàm số này bằng trang cuối trừ trang đầu, và hai trang ấy là $F(g(b))$ và $F(g(a))$:

$$\int_a^bf(g(t))\,g'(t)\,dt=\int_{g(a)}^{g(b)}f(u)\,du$$

Muốn thế, $f$ và $g'$ phải liên tục. Khi đó mọi thứ ở đây đều có tích phân, và $f$ có một trang trong sổ Nhiều.

Ba thứ phải đổi cùng lúc: chữ, bề rộng của các dải, và hai cận. Hai cận thì đọc trên đồng hồ mới, và sách giáo khoa gọi việc này là **đổi cận**. Quên một trong ba thì nói chung kết quả sẽ sai.

| Đã đổi những gì | Tích phân | Kết quả |
|---|---|---:|
| Chỉ chữ | $\int_0^2(1+t^2)\,dt$ | 4,67 |
| Chữ và tốc độ | $\int_0^4(1+t^2)\cdot2t\,dt$ | 144 |
| Chữ, tốc độ và hai cận | $\int_0^2(1+t^2)\cdot2t\,dt$ | 12 |

Số 144 không phải vô nghĩa. Đó là lượng nước của một buổi chiều dài bốn giờ theo đồng hồ bỏ túi.

## Đi tìm chiếc đồng hồ

Quy tắc này có ích nhất ở nơi chẳng có đồng hồ nào treo trên tường. Lấy $\int_0^2t\sqrt{1+t^2}\,dt$ chẳng hạn. Alice nhìn biểu thức dưới dấu căn và gọi nó là một chiếc đồng hồ: $u=1+t^2$. Tốc độ của nó là $2t$. Đứng trước dấu căn là $t$, tức là $\frac12\cdot2t$, đúng một nửa tốc độ. Khi $t=0$ đồng hồ này chỉ 1, khi $t=2$ nó chỉ 5. Vậy

$$\int_0^2t\sqrt{1+t^2}\,dt=\frac12\int_1^5\sqrt u\,du=\frac{5\sqrt5-1}3\approx3{,}393$$

Trang của $\sqrt u$ là $\frac23u\sqrt u$. Ông giữ sổ tìm ra ngay. Trang của các lũy thừa được ông cất trong một chiếc tủ, mỗi lũy thừa một ngăn kéo. Oliver thì không còn tin những giờ chạy vội, nên cậu tự tay cộng bốn dải của tích phân đầu, mỗi dải lấy chiều cao ở giữa. Cậu được 3,36.

Nếu không có chữ $t$ đứng trước thì chiếc đồng hồ này vô dụng. Ta phải nhân với tốc độ của nó, mà trong công thức lại không có gì để ghép thành tốc độ ấy. Vì thế câu hỏi đầu tiên luôn là: tốc độ của chiếc đồng hồ ta chọn có nằm đâu đó trong công thức không?

![Hình 4. Bên trái là phần đất dưới căn thức có thừa số đứng trước, từ 0 đến 2. Bên phải là phần đất dưới một nửa căn thức, từ 1 đến 5. Cả hai có diện tích 3,393.](figs/04-vi.svg)

## Khi đồng hồ chạy ngược

Trong giờ cuối trước buổi trưa, nước chảy ngược lên. Bánh xe quay ngược, và đồng hồ chạy lùi từ một giờ về mười hai giờ. (Ông giữ sổ ăn trưa lúc một giờ, rồi đến mười hai giờ lại thấy đói.) Nếu ta bắt đầu từ mười một giờ, tức là $t=-1$, thì quy tắc còn đúng không?

Theo đồng hồ tường, ta đi từ 1 lùi về 0, rồi tiến lên 4. Lúc lùi, nước chảy ngược nên được tính với dấu trừ, $-1{,}5$. Sau đó kim đi lại đúng quãng ấy theo chiều xuôi, và ta được $+1{,}5$. Quãng ấy được tính hai lần, một trừ một cộng, nên tự triệt tiêu. Từ 1 đến 4 còn lại $12-1{,}5=10{,}5$, và đó là $\int_1^4(1+u)\,du$. Quy tắc chỉ nhìn giờ đầu và giờ cuối trên đồng hồ. Vậy đồng hồ được phép chạy lùi.

Nhưng từ đầu đến cuối, lúc nào đồng hồ cũng phải có giờ để chỉ. Hãy lấy phần đất dưới $\frac1{1+x^2}$ từ $-1$ đến 1. Trên cả đoạn ấy chiều cao ít nhất là $\frac12$, nên diện tích ít nhất là 1. Bây giờ chọn đồng hồ $x=\frac1t$. Nó chỉ $-1$ khi $t=-1$ và chỉ 1 khi $t=1$, vậy hai cận đều khớp. Tốc độ của nó là $-\frac1{t^2}$. Ta nhân $\frac1{1+x^2}$, với $x=\frac1t$, với tốc độ ấy. Ở mẫu số ta được $\bigl(1+\frac1{t^2}\bigr)\cdot t^2=t^2+1$, và tích là $-\frac1{1+t^2}$. Đó vẫn là chiều cao cũ, thêm dấu trừ và đổi chữ, còn hai cận vẫn là $-1$ và 1. Như thế diện tích bằng số đối của chính nó. Chỉ có số 0 mới làm được vậy, mà diện tích này ít nhất là 1.

Sai ở đâu? Khi $t=0{,}1$ đồng hồ này chỉ 10, khi $t=0{,}01$ nó chỉ 100, còn khi $t=0$ nó không chỉ gì cả. Nó không bao giờ đi được từ $-1$ đến 1. Một chiếc đồng hồ hỏng giữa hai cận thì không dùng được.

![Hình 5. Đồng hồ một phần t. Trước 0 nó tụt xuống không dừng, sau 0 nó từ tít trên cao đi xuống. Tại 0 nó không chỉ giờ nào.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Đổi đồng hồ thì phải đổi ba thứ cùng lúc. Ba thứ gặp nhau ở một trang, rồi từ đó một nhánh dẫn đến chiếc đồng hồ nằm trong công thức, nhánh kia dẫn đến những đồng hồ chạy lùi hoặc hỏng.](figs/06-vi.svg)

Tiệc trà lần sau, giáo sư Abel cho ông giữ sổ mượn đồng hồ bỏ túi. Tiệc kéo dài đúng một tiếng, và trà nóng. Từ đó trong phòng phía tây có thêm một chiếc đồng hồ thứ hai, loại lên dây cót. Dưới chiếc mới, ông giữ sổ dán nhãn "Người", dưới chiếc cũ ông dán nhãn "Nước". Ông còn viết một lá đơn gửi trạm âu: đề nghị sông chảy cho đều hơn, ít nhất là từ ba giờ đến bốn giờ.

Buổi tối, ông cất trang của $\sqrt u$ vào tủ. Các ngăn kéo xếp theo số mũ: ngăn 2 có $\frac{u^3}3$, ngăn 1 có $\frac{u^2}2$, ngăn 0 có $u$. Đến ngăn kế tiếp bên dưới thì ông không có chìa khóa. Đó là ngăn của $\frac1u$.

## Bí mật toán học

> **Đổi biến.** Cho $g$ khả vi trên đoạn $[a,b]$ và có đạo hàm liên tục. Cho $f$ liên tục trên một khoảng chứa mọi giá trị $g(t)$. Khi đó $\displaystyle\int_a^bf(g(t))\,g'(t)\,dt=\int_{g(a)}^{g(b)}f(u)\,du$.

Cách đọc các ký hiệu: $g(t)$ là giờ mà chiếc đồng hồ kia chỉ, còn $g'(t)$ là tốc độ của nó. Nếu $g(b)$ nhỏ hơn $g(a)$ thì tích phân bên phải đi ngược, và khi đó nó bằng trừ tích phân từ $g(b)$ đến $g(a)$. Người ta viết gọn $du$ thay cho $g'(t)\,dt$.

Vì sao điều này đúng: $f$ liên tục nên theo phần thứ nhất của định lý cơ bản, nó có một nguyên hàm $F$. Theo quy tắc đạo hàm của hàm hợp, $F(g(t))$ có đạo hàm $f(g(t))\,g'(t)$. Đạo hàm này liên tục nên khả tích, điều này ta lấy từ Chương 10. Theo phần thứ hai, tích phân của nó là $F(g(b))-F(g(a))$, và đó cũng là tích phân của $f$ từ $g(a)$ đến $g(b)$.

Đồng hồ $g$ không cần phải tăng. Một giờ nào đó được phép hiện ra nhiều lần.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đổi đồng hồ là đổi bề rộng các dải | Tiệc trà dài mười sáu phút | Không làm mất nửa con sông |
| Thừa số là tốc độ của đồng hồ | Kim trên tường đi trong một quãng ngắn | Tìm ra phải nhân dải với bao nhiêu |
| Đổi cận: đọc hai cận trên đồng hồ mới | Trên tường là bốn, trong túi là hai | Lấy đúng đoạn cần lấy |
| Tìm đồng hồ có sẵn tốc độ | $1+t^2$, và chữ $t$ đứng trước | Làm cho căn thức thành dễ |
| Đồng hồ được lùi, không được hỏng | Ăn trưa lúc một giờ, đến mười hai giờ lại đói | Biết khi nào dùng được quy tắc |

## Thử nghĩ xem

1. Tính $\int_0^1x^2(1+x^3)^4\,dx$. Chiếc đồng hồ nào nằm trong công thức, và tốc độ của nó là bao nhiêu?
2. Tính $\int_0^1(2x+1)^5\,dx$. Chiếc đồng hồ này lúc nào cũng chạy một tốc độ.
3. Không cần phép tính dài: $\int_{-2}^2x^3(4+x^2)^7\,dx$ bằng bao nhiêu? Hãy xem ở hai cận thì đồng hồ $4+x^2$ chỉ mấy.

::: {.answers}
**Lời giải.** 1. Đồng hồ là $u=1+x^3$, tốc độ $3x^2$. Nó đi từ 1 đến 2, nên ta được $\frac13\int_1^2u^4\,du=\frac13\cdot\frac{32-1}5=\frac{31}{15}$. 2. Đồng hồ $u=2x+1$ có tốc độ 2 và đi từ 1 đến 3. Vậy tích phân bằng $\frac12\cdot\frac{3^6-1}6=\frac{728}{12}=\frac{182}3$. 3. Tốc độ là $2x$, và $x^3=x\cdot(u-4)$, nên quy tắc dùng được với $\frac12(u-4)u^7$. Ở cả hai cận đồng hồ đều chỉ 8. Tích phân từ 8 đến 8 bằng 0.
:::

## Ghi chú lịch sử

**Những chiếc đồng hồ chạy bằng nước.** Ở Ai Cập, đồng hồ nước đã được dùng từ năm 1500 trước Công nguyên. Nước chảy ra qua một lỗ ở đáy bình, và các vạch bên trong bình cho biết thời gian đã trôi qua. Bình càng vơi thì áp suất càng giảm và nước chảy càng chậm. Những chiếc đồng hồ đầu tiên không tính đến điều đó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "A history of time: Classical time", MacTutor History of Mathematics, Đại học St Andrews.*

**Mấy chữ đứng sau dấu tích phân.** Ngày 29 tháng 10 năm 1675, Gottfried Wilhelm Leibniz lần đầu viết dấu $\int$. Hai tuần sau, ngày 11 tháng 11, ông đặt $dx$ vào phía sau. Mẩu nhỏ ấy cho biết các dải được cắt theo đồng hồ nào. Khi đổi biến, người ta thay nó bằng một chữ khác và một tốc độ, $du=g'(x)\,dx$, và cách viết ấy gần như tự làm hết việc.

*Nguồn: J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics, Đại học St Andrews.*
