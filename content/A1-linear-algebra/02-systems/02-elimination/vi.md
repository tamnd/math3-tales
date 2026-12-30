---
title: Vị thám tử thích loại trừ
form: 2
---

Vào đúng ngày trở thành thám tử, Oliver bắt giữ một bao gừng. Cậu buộc dây quanh cổ bao, đặt nó ngồi lên ghế rồi chĩa đèn vào, vì đã đọc ở đâu đó rằng muốn biết sự thật thì phải làm như vậy. Bao gừng không nói gì. Oliver ghi vào sổ: thái độ đáng ngờ.

Chuyện bắt đầu từ mảnh giấy thứ hai trong tiệm ông Edmund. Mảnh này nói đến ba loại hàng, và chẳng loại nào biết một bao nặng bao nhiêu. Có ba lần cân.

| Phiếu | Trên cân có | Tổng cộng |
|---|---|---:|
| 1 | 1 bao gừng, 1 bao tiêu, 1 bao cà phê | 12 kg |
| 2 | 2 bao gừng, 1 bao tiêu, 1 bao cà phê | 17 kg |
| 3 | 1 bao gừng, 2 bao tiêu, 3 bao cà phê | 23 kg |

"Ba nhân chứng," Oliver nói, "mà ai cũng chỉ thấy nghi phạm đi cả nhóm."

Cậu nói đúng. Không phiếu nào cho biết khối lượng của riêng một bao. Làm sao tách được một bao ra khỏi nhóm, không cần hình vẽ và cũng không trông vào may rủi?

![Hình 1. Ba tờ phiếu. G là gừng, T là tiêu, C là cà phê.](figs/01-vi.svg)

## Hỏi vòng quanh

Gọi $x$, $y$, $z$ lần lượt là số ki-lô-gam của một bao gừng, một bao tiêu và một bao cà phê. Oliver hỏi bao gừng trước. Theo phiếu 1, gừng nặng bằng phần còn lại của $12$ sau khi bớt tiêu và cà phê:

$$x=12-y-z.$$

Vậy là phải biết tiêu. Cậu quay sang hỏi bao tiêu, lại nhìn vào phiếu 1, và biết rằng tiêu nặng $12-x-z$. Cậu đem điều đó thay vào dòng của gừng:

$$x=12-(12-x-z)-z=x.$$

Gừng nặng đúng bằng gừng. Oliver gạch chân hai lần rồi mới sực nhớ ra rằng điều này cậu đã biết từ bữa sáng. Cậu vừa đem phiếu 1 thay vào chính phiếu 1, mà một nhân chứng bị hỏi hai lần cùng một câu thì chỉ biết nói lại câu cũ. Muốn biết thêm điều gì, phải đem hai tờ phiếu *khác nhau* ra so với nhau.

::: {.verse}
**Hỏi cung bao gừng**

| "Khai mau, ngươi nặng bao nhiêu?"
| Bao gừng ngồi lặng, chẳng điều chi thưa.
| "Hỏi tiêu!" Hỏi đến quá trưa,
| Tiêu rằng: "Gừng hết, còn thừa là tôi."
| Quay sang gừng, hỏi lại rồi,
| Gừng rằng: "Tiêu hết, ấy thời còn tôi."
| Đi vòng, hỏi hết ba nơi,
| Biết thêm đúng chuyện biết rồi từ lâu.
:::

## Nhóm giống nhau thì bỏ đi

Alice đặt phiếu 1 ngay dưới phiếu 2. Cô gạch một bao tiêu trên cả hai phiếu, rồi một bao cà phê, rồi một bao gừng, cũng trên cả hai phiếu. Phiếu 1 chẳng còn gì. Phiếu 2 còn trơ lại đúng một bao gừng.

![Hình 2. Lấy phiếu 2 trừ phiếu 1. Những gì có trên cả hai phiếu đều bị gạch, chỉ còn một bao gừng.](figs/02-vi.svg)

Bao gừng ấy vốn đi chung nhóm với tiêu và cà phê. Trên phiếu 1 cũng có đúng nhóm ấy. Cả nhóm nặng bao nhiêu thì chưa ai biết, nhưng ở phiếu nào cũng nặng như nhau. Lấy phiếu 2 trừ phiếu 1, trừ cả vế trái lẫn vế phải, thì cả nhóm biến mất và chỉ còn một bao gừng: $17-12=5$ ki-lô-gam.

Ta được phép làm vậy vì phương trình đúng nghĩa là hai vế bằng nhau. Hai lượng bằng nhau, cùng bớt đi hai lượng bằng nhau, thì phần còn lại vẫn bằng nhau. Làm cho một ẩn biến mất theo cách này gọi là **khử** ẩn ấy.

Nhưng vừa rồi ta gặp may. Hai phiếu ấy chỉ khác nhau ở gừng. Nếu Alice lấy phiếu 3 trừ phiếu 1, gừng biến mất, nhưng còn lại một bao tiêu và hai bao cà phê, cộng lại nặng $23-12=11$ ki-lô-gam. Không bao nào đứng một mình cả. Có một trăm tờ phiếu thì không thể trông vào may mắn, nên ta cần một kế hoạch lần nào cũng dùng được.

## Bảng số có một vạch ngăn

Muốn theo kế hoạch thì giấy tờ phải gọn. Alice bỏ hết lời và chữ cái, dành cho mỗi ẩn một cột riêng. Sau một vạch dọc, cô ghi con số mà cân đã chỉ. Bảng này gọi là **ma trận mở rộng**, nghĩa là ma trận hệ số được thêm một cột.

![Hình 3. Ma trận mở rộng của ba tờ phiếu. Mỗi hàng là một phiếu, cột cuối là số ki-lô-gam trên cân.](figs/03-vi.svg)

Cột cuối phải cùng chịu mọi phép tính của ta. Ai lấy ba bao khỏi đĩa cân bên trái mà quên đĩa bên phải thì trong tay chỉ còn một tờ phiếu sai.

Kế hoạch như sau. Hàng 1 nhận việc khử $x$ ở tất cả các hàng bên dưới. Ở hàng 2, trước $x$ có số $2$, còn ở hàng 1 là số $1$. Vậy ta trừ đi hai lần hàng 1. Con số như thế, ở đây là $2$, gọi là **số nhân**. Hàng 3 có số $1$, nên chỉ cần trừ đi một lần hàng 1.

| | gừng | tiêu | cà phê | cân nặng |
|---|---:|---:|---:|---:|
| Hàng 2 | 2 | 1 | 1 | 17 |
| 2 lần hàng 1 | 2 | 2 | 2 | 24 |
| Hàng 2 mới | 0 | −1 | −1 | −7 |

Âm một bao tiêu thì chẳng tiệm nào bán, kể cả tiệm này. Thế nhưng tờ phiếu mới vẫn nói thật. Ta đã trừ quá tay một bao tiêu và một bao cà phê, và hai bao ấy cộng lại nặng $7$ ki-lô-gam. Nó chỉ nói có vậy.

Hàng 1 xong việc, từ đây không ai động đến nó nữa. Đến lượt hàng 2 khử $y$. Dưới số $-1$ của nó là số $1$, nên ta cộng hàng 2 vào hàng 3, và $y$ ở đó cũng biến mất.

![Hình 4. Ba bước đến dạng tam giác. Ô đậm là số dùng để khử các số bên dưới.](figs/04-vi.svg)

Con số làm việc khử trong cột của mình gọi là **phần tử trụ**. Cả cột phải xoay theo nó, như đòn cân xoay quanh cái trụ. Ở đây ba phần tử trụ là $1$, $-1$ và $1$. Số nhân luôn bằng số cần khử chia cho phần tử trụ. Nếu phần tử trụ là $2$ mà bên dưới là $3$, ta trừ đi $\tfrac32$ lần hàng chứa trụ.

## Xuống hết bậc rồi lại lên

Bảng còn lại có dáng một cầu thang, dưới các bậc toàn số $0$. Đọc hàng cuối: $0x+0y+1z=4$. Cuối cùng cà phê đã đứng một mình. Một bao cà phê nặng $4$ ki-lô-gam.

Bây giờ ta đi ngược lên. Hàng hai cho biết $-y-z=-7$. Đã biết $z$, nên $-y=-3$, và bao tiêu nặng $3$ ki-lô-gam. Hàng đầu cho biết $x+y+z=12$, nên bao gừng nặng $12-3-4=5$ ki-lô-gam. Đoạn đường ngược ấy gọi là **thế ngược**. Ở mỗi bậc chỉ còn thiếu đúng một ẩn, vì các hàng bên dưới đã cho biết những ẩn kia.

![Hình 5. Thế ngược, đi từ dưới lên. Mỗi đáp số được thay vào hàng ở trên.](figs/05-vi.svg)

Oliver chưa hài lòng. Theo cậu, vụ án nào chưa có lời khai thì chưa khép được. Thế là các nhân chứng bị hỏi lần cuối. Người ta hỏi những tờ phiếu *ban đầu*, không hỏi những tờ đã sửa:

$$5+3+4=12,\qquad 2\cdot5+3+4=17,\qquad 5+2\cdot3+3\cdot4=23.$$

Thử lại như vậy gần như chẳng tốn công, mà tìm ra được chỗ tính sai. Nhưng nó không tìm ra chỗ cân sai. Nếu cân chỉ $24$ mà ông Edmund ghi thành $23$, thì mọi phép tính của ta vẫn khớp rất đẹp với một tờ phiếu sai.

## Hai người cùng trừ một lúc

Oliver cởi dây cho bao gừng, giờ đã hết bị tình nghi, rồi đề nghị làm cho nhanh hơn. Hai người thì trừ cùng một lúc được chứ sao! Alice lấy phiếu 2 trừ phiếu 1, cậu lấy phiếu 1 trừ phiếu 2. Cả hai đều chép từ phiếu cũ, và cả hai xong việc trong khoảng thời gian của một người. Hai kết quả được đặt lên quầy.

![Hình 6. Hai phép trừ cùng một lúc. Hai phiếu mới nói cùng một điều, và ta mất một nhân chứng.](figs/06-vi.svg)

Phiếu của Alice ghi: một bao gừng nặng $5$. Phiếu của Oliver ghi: âm một bao gừng nặng âm $5$. Tiêu và cà phê đã biến khỏi cả hai phiếu. Giáo sư ngó qua vai hai đứa rồi hỏi bao tiêu nặng bao nhiêu.

Hai đứa tìm mãi. Hai nhân chứng đã chép bài của nhau, còn điều mà phiếu cũ biết về tổng của tiêu và cà phê thì mất hẳn. Giờ đây tiêu nặng $9$ ki-lô-gam, cà phê nặng $0$ cũng khớp cả ba tờ phiếu trên quầy, dù không khớp phiếu 1 cũ. Vì thế ta làm từng bước một, và bước nào cũng dùng các hàng như chúng đang có *lúc này*. Hàng đem đi trừ thì vẫn để nguyên trong bảng. Nhờ vậy, điều nó biết không bị mất.

## Số 0 nằm sai chỗ

Mảnh giấy tiếp theo trông y hệt mảnh này, chỉ khác lần cân thứ hai: $1$ bao gừng, $1$ bao tiêu, $2$ bao cà phê, tất cả $16$ ki-lô-gam. Alice khử gừng ở hàng 2 và hàng 3, rồi dừng bút. Đáng lẽ hàng 2 phải khử tiêu ở hàng 3, nhưng chính nó lại không có tiêu. Chỗ của phần tử trụ là số $0$.

Số $0$ thì không khử được gì. Trừ nó một lần hay một nghìn lần, số bên dưới vẫn y nguyên. Nhưng hàng 3 có tiêu. Các tờ phiếu nằm trên quầy theo thứ tự nào cũng được, nên Alice cho hai hàng đổi chỗ. Sau lần **đổi hàng** ấy, bảng đã có dạng tam giác.

![Hình 7. Chỗ của phần tử trụ là số 0. Hai hàng dưới đổi chỗ cho nhau.](figs/07-vi.svg)

Nếu mọi hàng bên dưới cũng có số $0$ ở cột này thì sao? Khi ấy đổi hàng cũng vô ích, và ta không có một đáp số duy nhất. Chuyện gì xảy ra lúc đó, truyện 2.4 sẽ kể.

| Trục trặc | Cách làm | Vì sao |
|---|---|---|
| Phần tử trụ khác $1$ | Lấy số cần khử chia cho phần tử trụ | Để hai số triệt tiêu vừa khít |
| Phần tử trụ là $0$ | Đổi chỗ với một hàng bên dưới | Số $0$ không khử được gì |
| Bên dưới cũng toàn số $0$ | Dừng lại, đọc truyện 2.4 | Không có đáp số duy nhất |
| Hai bước sửa hàng của nhau | Làm xong bước này mới đến bước kia | Nếu không sẽ mất một tờ phiếu |

Kế hoạch này không cần biết có bao nhiêu loại bao. Năm loại hàng thì cầu thang có năm bậc, một trăm loại thì một trăm bậc. Vì thế người ta giao nó cho máy. Kỹ sư muốn biết từng thanh của cây cầu chịu lực bao nhiêu thì viết phương trình cho mỗi mối nối, rồi để máy tính dựng cầu thang.

![Hình 8. Cầu thang của năm ẩn. Dấu chấm là số bất kỳ, ô đậm là phần tử trụ, bên dưới chỉ có số 0.](figs/08-vi.svg)

## Con đường đã đi

![Hình 9. Đường đi từ các tờ phiếu đến đáp số đã thử lại.](figs/09-vi.svg)

Bao gừng được đưa về kệ. Từ đó đến nay nó chưa bao giờ nhắc lại chuyện này.

::: {.verse}
**Bài vè cầu thang**

| Hai bên cùng bớt như nhau,
| Phiếu kia trước đúng thì sau đúng liền.
| Hàng trên khử ẩn đầu tiên,
| Hàng hai khử ẩn kế liền phía sau.
| Xuống cho hết bậc thang sâu,
| Còn trơ một ẩn, lộ mau tức thì.
| Quay lên, từng bậc mà đi,
| Mỗi hàng một ẩn, khó gì mà lo.
| Xong rồi, chớ vội reo hò,
| Đem ra phiếu cũ, hỏi cho thật tường.
:::

Ông Edmund đứng xem từ đầu đến cuối, mặt mỗi lúc một tái. Mấy tờ phiếu trên quầy đâu còn là phiếu của ông. Trong đó có số $0$, có cả những bao nặng chưa bằng không, và trong ba lần cân ấy thì hai lần chiếc cân của ông chưa hề biết đến. Đáp số lại lấy ra từ những tờ phiếu đã bị sửa. Làm sao chắc được rằng khi sửa phiếu, ta không sửa luôn cả đáp số?

## Bí mật toán học

> **Ma trận mở rộng:** bảng $[A\mid\mathbf b]$, tức là $A$ có thêm một cột là vế phải $\mathbf b$.
>
> **Một bước khử:** nếu phần tử trụ $p$ nằm ở hàng $j$, còn số $q$ nằm bên dưới nó ở hàng $i$, ta thay
>
> $$\text{hàng }i\;\longrightarrow\;\text{hàng }i-\frac qp\cdot\text{hàng }j.$$
>
> Khi đó chỗ của $q$ thành số $0$. Nếu $p=0$, trước hết phải đổi chỗ với một hàng bên dưới có số khác $0$ ở cột này.
>
> **Dạng tam giác:** nếu hệ có $n$ phương trình, $n$ ẩn và cả $n$ phần tử trụ đều khác $0$, thì thế ngược từ hàng cuối lên hàng đầu cho đúng một nghiệm.

Mũi tên đọc là "trở thành". Với mấy tờ phiếu của ta, bước đầu tiên có $p=1$, $q=2$, $j=1$, $i=2$: hàng 2 trở thành hàng 2 trừ hai lần hàng 1. Vạch dọc trong $[A\mid\mathbf b]$ chỉ là hàng rào, để khỏi nhầm cân nặng với số bao.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khử ẩn | Nhóm giống nhau rời khỏi cả hai phiếu | Bỏ đi một ẩn dù chưa biết nó bằng bao nhiêu |
| Ma trận mở rộng | Bảng số có hàng rào trước cột cân nặng | Tính không cần chữ, không quên vế phải |
| Phần tử trụ và số nhân | Một hàng dọn sạch cột bên dưới | Biết trừ hàng nào, trừ mấy lần |
| Thế ngược | Xuống cầu thang rồi lại lên | Tìm lần lượt từng ẩn |
| Đổi hàng | Hai tờ phiếu đổi chỗ trên quầy | Tránh số $0$ ở chỗ phần tử trụ |
| Thử lại | Hỏi các nhân chứng ban đầu | Tìm ra chỗ tính sai |

## Thử nghĩ xem

1. Giải hệ $x+y=7$, $3x+y=15$ bằng một bước khử và thế ngược. Số nhân là bao nhiêu?
2. Oliver lấy phiếu 2 trừ hai lần phiếu 1 nhưng quên cột cuối. Phiếu mới nói gì về tiêu và cà phê, và làm sao thấy được nó sai?
3. Ở dạng tam giác trong Hình 4, ông Edmund sửa số $12$ của hàng đầu thành $13$. Khối lượng của những bao nào thay đổi?

::: {.answers}
**Lời giải.** 1. Số nhân là $3$. Hàng hai trở thành $0x-2y=-6$, nên $y=3$ và $x=4$. 2. Phiếu ghi $-y-z=17$, tức là tiêu và cà phê cộng lại nặng âm $17$ ki-lô-gam. Sai ở cột cuối: cậu chưa trừ đi hai lần $12$. 3. Chỉ có gừng, thành $6$ ki-lô-gam. Khi thế ngược, hàng đầu được dùng sau cùng, lúc ấy cà phê và tiêu đã biết rồi.
:::

## Ghi chú lịch sử

**Que tính trên bàn tính toán.** Phương pháp trong truyện này nằm ở chương tám của *Cửu chương toán thuật*, một cuốn sách Trung Hoa khoảng hai nghìn năm tuổi. Ẩn ở đó không phải là bao hàng mà là những bó lúa tốt, lúa vừa và lúa xấu. Người ta xếp que tính lên một mặt bàn kẻ ô, mỗi cột là một phương trình. Rồi họ lấy cột này trừ đi một số lần cột kia, cho đến khi còn lại một hình tam giác. Đó chính là cầu thang của chúng ta, đặt nằm nghiêng.

*Nguồn: J. F. Grcar, "How Ordinary Elimination Became Gaussian Elimination", Historia Mathematica 38, 2011.*

**Con ong và một cái tên nhầm.** Khoảng năm 1670, Isaac Newton nhận xét rằng các sách đại số nhập môn đều bỏ quên quy tắc này, mà theo ông, thiếu nó thì sách chưa đầy đủ. Trong câu ấy ông viết chữ *be* thành *bee*, nghĩa là con ong. Ngày nay người ta gọi phương pháp này là phép khử Gauss. Nhưng chính Gauss lại gọi nó là phép khử thông thường, vì nó đã cũ từ trước khi ông ra đời. Tên ông chỉ được gắn vào sau Chiến tranh thế giới thứ hai, do một sự hiểu lầm. Xem ra bao gừng không phải là kẻ duy nhất bị gán cho một việc mình không làm.

*Nguồn: J. F. Grcar, "How Ordinary Elimination Became Gaussian Elimination", Historia Mathematica 38, 2011.*
