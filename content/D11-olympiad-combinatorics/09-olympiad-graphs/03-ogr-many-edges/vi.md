---
title: Sợi dây thứ mười
form: 2
quote: "Người ta bảo tiến thoái lưỡng nan là khổ. Ở đó ít ra còn có chỗ để tiến với thoái."
by: "Magnus, vừa nói vừa xoa hai khuỷu tay"
---

Bác thợ mộc không muốn ai ngã vào tam giác. Bác đã thấy cảnh ấy một lần. Ba cái cọc có dây nối từng đôi một, rồi một người nặng ký ngã vào giữa. Sợi thứ nhất hất anh ta sang sợi thứ hai, sợi thứ hai hất sang sợi thứ ba, sợi thứ ba hất về sợi thứ nhất. Magnus tốt bụng vừa thử lại cho bác xem. Mãi đến sau bữa súp anh mới ra được.

Bây giờ phải dựng một võ đài mới có sáu cọc, mà bác thợ mộc thì ăn công theo số sợi dây. Cho nên bác muốn chăng càng nhiều dây càng tốt, theo luật sau:

- Mỗi sợi dây nối hai cọc, và giữa hai cọc có nhiều nhất một sợi.
- Không được có ba cọc mà hai cọc nào trong đó cũng có dây nối. Như thế là một tam giác.
- Dây được phép bắt chéo trên không. Hình nhỏ do các dây bắt chéo tạo ra, không đủ ba cọc ở ba góc, thì bác không tính là tam giác, vì ở đó dây tự trượt ra.

Bác chăng được nhiều nhất bao nhiêu sợi?

![Hình 1. Bên trái là võ đài cũ với người mắc kẹt, bên phải là võ đài ấy vẽ thành cọc và dây. Ba cọc 1, 2 và 3 tạo thành tam giác.](figs/01-vi.svg)

Tấm lưới bên phải không cho biết cọc cao bao nhiêu, dây dài bao nhiêu và ai đang nằm ở giữa. Nó chỉ giữ lại hai cọc nào được nối, mà luật cũng chỉ nói đến điều đó. Muốn thử, bạn chỉ cần sáu dấu chấm trên giấy và một cây bút chì. Bỏ ra mười phút cũng đáng.

## Đầy chưa phải là nhiều nhất

Oliver bắt đầu từ cọc 1, và nối cọc ấy với tất cả các cọc kia. Được năm sợi. Rồi cậu tìm chỗ cho sợi thứ sáu. Hai cọc nào trong số còn lại cũng đã nối với cọc 1, nên thêm một sợi giữa chúng là khép thành tam giác. Lưới đã đầy. Không thêm được sợi nào nữa, và cậu đã thử hết mọi cặp. Cậu cược cả chậu bát vào số năm.

Cậu nói về tấm lưới của mình thì không sai câu nào. Nhưng Alice đã vẽ một tấm lưới khác: năm cọc nối thành một vòng, cọc thứ sáu nối với hai cọc không kề nhau trong vòng. Lưới này có bảy sợi, và cũng đầy. Vậy "đầy" chỉ có nghĩa là *tấm lưới này* không thêm được nữa. Nó không nói gì về một tấm lưới bắt đầu theo cách khác. Cứ thêm dây đến khi hết thêm được thì sẽ tới lúc phải dừng, nhưng dừng ở đâu còn tùy lúc đầu.

![Hình 2. Hai tấm lưới đầy. Bên trái không thêm được sợi thứ sáu, bên phải không thêm được sợi thứ tám, nếu không muốn có tam giác.](figs/02-vi.svg)

Thế còn nhiều hơn bảy? Cứ thử thì còn lâu mới hết, vì sáu cọc có 15 cặp, mỗi cặp hoặc có dây hoặc không. Ta cần một lý do vì sao không thể có quá nhiều dây.

## Hai đầu của một sợi dây

Tìm tam giác thì phải để mắt đến ba cọc một lúc. Alice chỉ nhìn hai cọc, ở hai đầu của một sợi dây. Giả sử sợi dây nối $u$ với $v$. Nếu có một cọc là hàng xóm của cả hai thì cọc ấy cùng với $u$ và $v$ là một tam giác. Vậy trong tấm lưới không có tam giác, hàng xóm của $u$ và hàng xóm của $v$ là những cọc khác nhau.

Nhưng tất cả chỉ có sáu cọc. Đếm số hàng xóm ở mỗi đầu rồi cộng lại thì nhiều nhất là sáu. (Bản thân $u$ được đếm ở đầu $v$, còn $v$ được đếm ở đầu $u$.) Số sợi dây buộc vào một cọc là **bậc** của cọc ấy, viết là $\deg$. Khi đó ta có một dòng ngắn:

$$\deg u+\deg v\le 6.$$

Lấy vài con số. Nếu một đầu có 3 sợi, đầu kia có 4 sợi, thì cần bảy chỗ mà chỉ có sáu. Vậy có một cọc đã bị đếm hai lần, và chính cọc ấy khép thành tam giác.

![Hình 3. Hai đầu của một sợi dây. Trái: 3 và 3, ai cũng có chỗ. Phải: 3 và 4, một cọc bị đếm hai lần, và ở đó có tam giác.](figs/03-vi.svg)

Bây giờ cho bác thợ mộc một tấm lưới bất kỳ không có tam giác. Chọn một sợi dây, rồi nhổ cả hai cọc ở hai đầu, mang theo mọi sợi dây buộc vào chúng. Có bao nhiêu sợi mất đi? Nhiều nhất là $6-1=5$, vì sợi nối hai cọc ấy đã được đếm ở cả hai đầu. Còn lại bốn cọc, và phần lưới còn lại cũng không có tam giác. Vậy lại chọn một sợi trong đó và làm như trước. Lần này chỉ có bốn cọc, nên hai đầu cộng lại nhiều nhất là 4, và nhiều nhất 3 sợi mất đi. Còn hai cọc, với nhiều nhất một sợi dây. Nếu giữa chừng đã hết dây thì tổng số chỉ nhỏ hơn mà thôi.

$$5+3+1=9$$

![Hình 4. Mỗi lần nhổ hai cọc: lần đầu mất nhiều nhất 5 sợi, lần sau nhiều nhất 3, lần cuối nhiều nhất 1.](figs/04-vi.svg)

Vậy dù bắt đầu từ tấm lưới nào, số dây cũng không bao giờ quá chín. Đó là một nửa câu trả lời. Nửa kia phải chỉ ra được chín sợi. Ba bước trên đã mách cách làm: không được phí chỗ nào, nên với mỗi sợi dây, hai đầu phải dùng hết cả sáu chỗ. Đặt ba cọc một bên, ba cọc một bên, rồi nối mỗi cọc với cả ba cọc đối diện. Thế là $3\cdot3=9$ sợi. Muốn có tam giác thì phải có hai cọc cùng bên nối với nhau, mà ở đây không có.

::: {.verse}
**Người trong tam giác**

| Tựa vào một sợi, hất ra,
|     Sợi hai đón lấy, hất qua rất giòn.
| Sợi ba góp nốt cho tròn,
|     Đưa anh về đúng lối mòn vừa đi.
|
| Một dây để dựa ngủ khì,
|     Hai dây vẫn hở, tức thì chui ngang.
| Ba dây khép kín đàng hoàng,
|     Người như quả bóng, hoang mang nảy quanh.
:::

Với số cọc $n$ nào cũng làm được như vậy. Mỗi lần nhổ hai cọc, và các bước là $n-1$, $n-3$, cứ thế xuống dần. Tấm lưới tốt nhất là nửa số cọc đứng đối diện với nửa kia. Nếu $n$ lẻ thì một bên hơn một cọc.

| Số cọc | Các bước | Nhiều dây nhất | Lưới tốt nhất |
|:-:|---|:-:|:-:|
| 4 | $3+1$ | 4 | 2 đối 2 |
| 5 | $4+2$ | 6 | 2 đối 3 |
| 6 | $5+3+1$ | 9 | 3 đối 3 |
| 7 | $6+4+2$ | 12 | 3 đối 4 |
| 8 | $7+5+3+1$ | 16 | 4 đối 4 |

Hãy nhìn dòng 8 cọc. Có bốn bước, mà $7+1$ và $5+3$ đều bằng 8. Vậy trung bình mỗi bước là 4, và tổng là $4\cdot4$. Với $n$ chẵn nào cũng có $\frac n2$ bước, trung bình mỗi bước là $\frac n2$, và tổng là $\frac n2\cdot\frac n2=\frac{n^2}4$. Với $n$ lẻ, bước cuối cùng là 2, và còn lại một cọc đứng một mình. Khi đó tổng là $\frac{n^2-1}4$, tức là $\frac{n^2}4$ làm tròn xuống.

## Thừa một sợi dây

Bác thợ mộc buộc đủ chín sợi, ba cọc đối ba cọc. Trong túi bác còn một sợi thứ mười. Bác tiếc, và hỏi thêm một tam giác nho nhỏ thì đã sao.

Các cọc 1, 2, 3 đứng một bên, 4, 5, 6 đứng bên kia. Mọi cặp nối sang bên đối diện đã có dây, nên sợi thứ mười phải nối hai cọc cùng bên. Bác buộc nó giữa 1 và 2. Nhưng cọc 4 là hàng xóm của cả hai, cọc 5 cũng thế, cọc 6 cũng thế. Vậy là lưới có ngay ba tam giác một lúc. Magnus vừa tựa thử vào sợi dây mới, thế là anh nảy qua đủ cả ba.

![Hình 5. Trái: tấm lưới với sợi thứ mười nối 1 với 2. Phải: ba tam giác của nó, vẽ từng cái một: 1, 2, 4 và 1, 2, 5 và 1, 2, 6.](figs/05-vi.svg)

Có phải chỉ vì tấm lưới này xui không? Với mười sợi dây, người ta có thể bắt đầu theo cách khác. Oliver cược rằng ai khéo thì chỉ bị một tam giác. Cách đếm ở hai đầu trả lời được cả câu này, nếu ta đếm cho từng sợi dây rồi cộng lại. Nếu số dây ở hai đầu một sợi cộng lại được 7 thì ít nhất một hàng xóm bị đếm hai lần. Nếu được 8 thì ít nhất hai hàng xóm, và cứ thế. Tổng vượt quá sáu bao nhiêu thì có ít nhất bấy nhiêu hàng xóm chung. Trong lưới của bác thợ mộc thì như sau:

| Sợi dây | Số dây ở hai đầu | Vượt quá sáu | Hàng xóm chung |
|---|:-:|:-:|:-:|
| 1 với 2 | $4+4=8$ | 2 | 3 |
| sáu sợi từ 1 hoặc 2 sang 4, 5, 6 | $4+3=7$ | 1 mỗi sợi | 1 mỗi sợi |
| ba sợi từ 3 sang 4, 5, 6 | $3+3=6$ | 0 | 0 |
| cộng tất cả | | $2+6=8$ | $3+6=9$ |

Mỗi hàng xóm chung cho một tam giác chứa sợi dây ấy. Mỗi tam giác có ba sợi dây, nên cột cuối đếm nó ba lần: $9=3\cdot3$ tam giác.

Còn với một tấm lưới bất kỳ có mười sợi dây thì sao? Ta cũng làm thế: với từng sợi, lấy số dây ở hai đầu cộng lại, rồi cộng cả mười kết quả. Ta được gì? Cọc có $d$ sợi dây góp số $d$ một lần cho mỗi sợi của mình, nên góp tất cả $d\cdot d$. Mười sợi dây có 20 đầu, chia cho sáu cọc. Tổng các bình phương nhỏ nhất khi chia đều nhất có thể: nếu một cọc hơn cọc khác từ hai sợi trở lên, chuyển bớt một đầu sang thì tổng các bình phương giảm. (Ở đây ta chỉ nghĩ đến các con số. Từ 5 và 3 thành 4 và 4, tổng giảm từ $25+9=34$ xuống $16+16=32$.) Cách chia đều nhất là 4, 4, 3, 3, 3, 3, và khi ấy

$$16+16+9+9+9+9=68.$$

Mười nhân sáu là 60. Vậy trong mọi tấm lưới có mười sợi dây, cột thứ ba của bảng như trên cộng lại ít nhất là $68-60=8$. (Sợi nào hai đầu cộng lại chỉ được 5 thì góp $-1$ vào cột ấy. Điều này không hại gì: sợi ấy có ít nhất 0 hàng xóm chung, mà 0 lớn hơn $-1$.) Cho nên cột cuối cộng lại cũng ít nhất là 8. Cột này đếm mỗi tam giác ba lần. Hai tam giác chỉ cho 6, vậy phải có ít nhất 3. Oliver tìm chỗ hở trong lập luận này cho đến khi nước rửa bát sôi.

## Khi phép đếm không nói gì

Cách này dùng được khi có nhiều cặp được nối và câu hỏi nhắm vào ba đối tượng nối nhau từng đôi. Đừng đi tìm bộ ba. Hãy lấy một cặp đã nối, rồi cộng số hàng xóm ở hai đầu. Nếu tổng lớn hơn số chỗ thì ở đó có một tam giác.

Nếu chỉ biết lưới có chín sợi dây thì phép đếm không nói gì. Khi mỗi cọc có 3 sợi, tổng các bình phương là $6\cdot9=54$, mà chín nhân sáu cũng là 54. Không dư gì cả, và cả hai điều đều có thể xảy ra. Ba đối ba thì không có tam giác. Nhưng cũng có thể lấy hai tam giác rồi nối chúng bằng ba sợi dây. Lưới ấy cũng có chín sợi, mỗi cọc ba sợi, và có hai tam giác. Vậy phải xem tận mắt tấm lưới. Còn nếu có một sợi dây mà đầu này 4 sợi, đầu kia 3 sợi, thì phép đếm lại lên tiếng.

![Hình 6. Hai tấm lưới đều có chín sợi dây, mỗi cọc ba sợi. Bên trái không có tam giác, bên phải có hai.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ tấm lưới đầy đến sợi dây thứ mười.](figs/07-vi.svg)

Bác thợ mộc viết mấy dòng lên một tấm ván rồi vít vào cọc 1.

::: {.verse}
**Ba đối ba**

| Bên này đứng ba cọc,
|     Bên kia ba cọc chờ.
| Chín dây bắc sang hết,
|     Cùng bên thì làm ngơ.
|
| Thêm dây thứ mười nữa,
|     Buộc hai cọc cùng bên.
| Nhìn sang phía đối diện,
|     Ba tam giác hiện lên.
:::

Magnus được mời ngồi ghế, còn sợi dây thứ mười thì cuộn lại làm đệm cho anh. Bác thợ mộc thu dọn đồ nghề, để lại một hộp thẻ gỗ ghi các số 1, 2, 3 và tiếp nữa. Sợi dây nào trên võ đài cũng phải mang một số, để khi mòn còn biết đường đặt sợi mới. Oliver vừa treo mấy tấm thẻ đầu tiên thì bác thợ mộc ngoái lại từ cửa. Bác bảo việc này cũng có luật: ở mỗi cọc, các con số phải hợp nhau. Số trên dây mà cũng có lúc không hợp nhau, là thế nào nhỉ?

## Bí mật toán học

> **Không có tam giác:** nếu một đồ thị có $n$ đỉnh và không có tam giác thì $\deg u+\deg v\le n$ với mỗi cạnh nối $u$ và $v$.
>
> **Định lý Mantel:** đồ thị có $n$ đỉnh và không có tam giác thì có nhiều nhất $\frac{n^2}4$ cạnh, làm tròn xuống. Một nửa số đỉnh đối diện với nửa kia thì đạt số này.
>
> **Lý do:** bỏ hai đỉnh ở hai đầu một cạnh thì mất nhiều nhất $n-1$ cạnh. Còn lại $n-2$ đỉnh, và ta làm tiếp như thế.
>
> **Nhiều cạnh hơn:** đồ thị có $m$ cạnh thì có ít nhất $\dfrac{m(4m-n^2)}{3n}$ tam giác. Nếu $m\le\frac{n^2}4$ thì số này không dương, và ta không biết thêm được gì.

Ở đây $\deg u$ là số sợi dây buộc vào $u$. Dòng cuối là phép đếm trong truyện viết bằng chữ. Bậc trung bình là $a=\frac{2m}n$, và không nhất thiết là số nguyên. Cộng $(d-a)^2$ với mọi bậc $d$ thì được một số không âm. Số ấy đúng bằng tổng các bình phương $d^2$ trừ đi $n\cdot a^2$. Vậy tổng các bình phương ít nhất là $n\cdot a^2=\frac{4m^2}n$. Lấy số ấy trừ đi $n$ cho mỗi cạnh trong $m$ cạnh, rồi chia cho 3. Với $n=6$ và $m=10$ ta được $\frac{10\cdot4}{18}\approx2{,}2$, vậy có ít nhất 3 tam giác.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Đầy chưa phải là nhiều nhất | Ngôi sao năm sợi dây | Không tin một tấm lưới chỉ vì hết thêm được |
| Hai đầu một sợi dây | Bảy đầu dây cho sáu chỗ | Biết có tam giác mà không phải đi tìm |
| Nhổ hai cọc một lần | $5+3+1$ | Chứng tỏ chín là nhiều nhất |
| Nửa này đối nửa kia | Ba cọc bên này, ba cọc bên kia | Chứng tỏ chín là làm được |
| Cộng kết quả của mọi sợi dây | Cọc có $d$ sợi góp $d\cdot d$ | Đếm tam giác trong mọi tấm lưới |
| Phép đếm không nói gì | Hai tam giác nối nhau bằng ba sợi | Biết khi nào phải xem tận mắt |

## Thử nghĩ xem

1. Hai đầu một sợi dây có tổng cộng nhiều nhất 6 hàng xóm. Vì sao khi nhổ hai cọc ấy chỉ mất 5 sợi dây mà không phải 6?
2. Năm cọc có thể có 6 sợi dây mà không có tam giác. Có tấm lưới đầy nào với năm cọc mà chỉ có 5 sợi không?
3. Một bữa tiệc có mười người, trong đó 26 cặp quen nhau. Không cần hỏi ai, bạn nói được điều gì?

::: {.answers}
**Lời giải.** 1. Sợi dây nối hai đầu ấy được đếm ở cả hai đầu. Vậy số sợi dây khác nhau ít hơn một. 2. Có, đó là vòng năm cọc. Nối hai cọc chưa phải hàng xóm thì chúng đã có một hàng xóm chung, và một tam giác khép lại. Một tấm lưới đầy khác là ngôi sao, chỉ có 4 sợi. 3. Nếu không có tam giác thì nhiều nhất $\frac{100}4=25$ cặp. Vậy có ba người quen nhau từng đôi. Công thức cuối còn cho $\frac{26\cdot4}{30}\approx3{,}5$, nghĩa là có ít nhất 4 bộ ba như vậy.
:::

## Ghi chú lịch sử

**Vừa kéo dây điện vừa nghĩ.** Năm 1907, W. Mantel in câu hỏi của truyện này thành bài số 28 trong một tuyển tập bài toán của Hà Lan. Từ năm 1940, nhà toán học Hungary Paul Turán nhiều lần bị đưa vào các trại lao động cưỡng bức, ở đó ông phải kéo dây điện trên các cột. Ông không có sách, chỉ ghi kết quả lên những mẩu giấy vụn. Sau này ông kể với một người bạn rằng những ý hay nhất của ông đến trong lúc kéo dây, vì khi ấy ông được ở một mình và không ai để ý là ông đang suy nghĩ. Một trong những ý ấy là lý thuyết đồ thị cực trị. Chẳng hạn, nó hỏi một đồ thị có thể có bao nhiêu cạnh nếu bị cấm chứa một hình nào đó. Năm 1944 ông được tự do. Hai em trai và em gái của ông đều mất trong chiến tranh.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Paul Turán", MacTutor; E. W. Weisstein, "Mantel's Theorem", MathWorld.*
