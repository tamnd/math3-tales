---
title: Ai là người nổi tiếng nhất thành phố?
form: 2
---

Tòa báo hỏi độc giả: ai là người nổi tiếng nhất thành phố? Đến chín giờ tối thì đã có ba người thắng cuộc. Bác thợ bánh thắng vì ai cũng ăn bánh mì. Thuyền trưởng chuyến phà thắng vì ai cũng cần sang sông. Nhà thiên văn thì bảo mình đã thắng từ mấy năm trước, chỉ có điều không ai để ý.

Bà Eleanor, chủ bút, bưng thùng phiếu đặt lên bàn. Ngày trước bà chơi dương cầm, rồi phải nghỉ vì nốt sai nào bà cũng nghe thấy. Lần này bà nghe thấy một nốt sai trong mấy con số. Trong thùng chỉ có mười bảy lá phiếu, mà mười ba lá ghi tên bác thợ bánh.

| Tên trên phiếu | Số phiếu | Ai viết |
|---|---:|---|
| Thợ bánh | 13 | Nhà thiên văn và mười hai anh em họ của thợ bánh |
| Bác sĩ | 2 | Nhà thiên văn và thợ bánh |
| Nhà thiên văn | 1 | Thuyền trưởng |
| Thuyền trưởng | 1 | Bác sĩ |

Mỗi người anh em họ được phát một chiếc bánh nóng. Trong thành phố chưa ai nghe nói tới họ, và cũng không lá phiếu nào ghi tên họ. (Nhà thiên văn không quyết định được nên viết hai tên trên hai lá phiếu.)

Nếu phiếu nào cũng tính như nhau thì tiếng tăm có giá bằng một chiếc bánh. Bà Eleanor muốn một cách đếm khác. Lúc Alice mang bài thơ đến tòa báo, bà đang đi đi lại lại trong phòng.

## Một vòng tròn khép kín

Alice kể lại lời ông chủ sạp sách: người quan trọng là người được những người quan trọng giới thiệu. Oliver phì cười. Thế thì khác gì cuốn từ điển ghi "mèo: xem mẹ của mèo con", rồi "mèo con: xem con của mèo". Muốn biết bác sĩ có quan trọng không thì phải biết thợ bánh có quan trọng không, muốn thế lại phải hỏi đến nhà thiên văn, rồi đến thuyền trưởng, mà thuyền trưởng thì do bác sĩ giới thiệu.

Hết bánh, mấy người anh em họ đã ra về, nên Alice bắt đầu với bốn người còn lại. Từ mỗi người, cô vẽ mũi tên đến những ai được người ấy giới thiệu.

![Hình 1. Bốn người và những lời giới thiệu. Mũi tên đi từ người giới thiệu đến người được giới thiệu.](figs/01-vi.svg)

Rồi cô nói lại quy tắc cho thật rõ. Mỗi người có một trọng lượng. Ai cũng chia đều trọng lượng của mình cho những người mình giới thiệu. Và trọng lượng của một người là tổng các phần người ấy nhận được.

Giả sử thợ bánh nặng $1$. Phần ấy do nhà thiên văn gửi tới, mà nhà thiên văn chỉ cho thợ bánh một nửa, vậy nhà thiên văn nặng $2$. Cả $2$ ấy đến từ thuyền trưởng, nên thuyền trưởng nặng $2$. Cũng thế, bác sĩ nặng $2$. Giờ đi nốt đoạn cuối của vòng: bác sĩ nhận một nửa của nhà thiên văn, là $1$, và trọn $1$ của thợ bánh. Cộng lại được $2$, đúng như vừa nói.

![Hình 2. Bộ trọng lượng 2, 1, 2, 2 khớp với chính nó. Mỗi người nhận bao nhiêu thì chuyển đi bấy nhiêu.](figs/02-vi.svg)

Vòng tròn đã khép. Từ điển mà đi vòng tròn thì chẳng nói được gì, nhưng ở đây mỗi mũi tên mang một con số, và chỉ có một bộ tỉ lệ khớp với tất cả các mũi tên. Chia cho tổng, ta được $\tfrac27$, $\tfrac17$, $\tfrac27$, $\tfrac27$.

Hãy so thợ bánh với thuyền trưởng. Không kể anh em họ, mỗi người chỉ có một lời giới thiệu. Thế mà thuyền trưởng nặng gấp đôi, vì ông là người duy nhất bác sĩ chọn, còn thợ bánh chỉ là một trong hai người nhà thiên văn chọn. Lời giới thiệu đáng giá hơn khi đến từ một người có trọng lượng, và khi người ấy không giới thiệu lan man.

## Oliver đi gõ cửa từng nhà

Có cách nào tìm ra những trọng lượng này mà không cần khôn khéo gì không? Hôm ấy Oliver chẳng thấy mình khôn khéo chút nào, nên cậu là người thích hợp nhất để thử. Cậu gõ cửa một nhà và hỏi: "Cháu nên đến thăm ai ạ?" Nếu chủ nhà viết hai tên, cậu chọn bừa một trong hai. Rồi cậu đến nhà ấy, và lại hỏi.

Cậu không biết rằng mình đã thành ông Arthur trong truyện trước, người đi từ quảng trường này sang quảng trường khác theo đồng xu. Bốn cánh cửa là bốn nơi. Bảng khả năng của cậu là một ma trận có mỗi cột cộng lại bằng $1$, ta gọi là $M$. Cột của ai cho biết từ nhà người ấy Oliver sẽ đi đâu.

![Hình 3. Ma trận M. Nhà thiên văn giới thiệu hai người, nên mỗi người được một nửa.](figs/03-vi.svg)

Nếu Oliver cứ đi mãi, tỉ lệ số lần cậu ghé mỗi nhà sẽ ổn định lại, và các tỉ lệ ấy thỏa mãn

$$M\,\mathbf r=\mathbf r.$$

Đó chính là câu của Alice: trọng lượng của một người là tổng các phần người ấy nhận được. Vậy trạng thái dừng của cuộc đi cũng là bảng trọng lượng. Trong $700$ lần ghé, Oliver đến nhà thiên văn, thuyền trưởng và bác sĩ mỗi nơi chừng $200$ lần, đến thợ bánh chừng $100$ lần. Một nhà là quan trọng nếu người khách đi vu vơ hay đứng trước cửa nhà ấy.

Cách làm này gọi là **PageRank**. Người ta nghĩ ra nó cho mạng Internet, ở đó mỗi người là một trang web, mỗi lời giới thiệu là một liên kết. Người khách cứ bấm liên kết một cách ngẫu nhiên được gọi là **người lướt web ngẫu nhiên**.

## Chín tách trà

Mọi việc đều ổn cho tới khi cậu ra khỏi bốn con phố ấy. Dưới lá phiếu của mình, bác sĩ còn ghi thêm bằng bút chì tên một cô Mận nào đó, và Oliver tìm đến.

::: {.verse}
**Hai chị em**

| Cậu gõ cửa cô Mận:
| "Cháu nên đến thăm ai?"
| "Sang Mơ," cô đáp gọn,
| Rót trà, thêm bánh khoai.
|
| Cậu gõ cửa cô Mơ:
| "Cháu nên thăm ai nữa?"
| "Sang Mận," cô đáp liền,
| Rót trà, thêm bánh sữa.
|
| Mận sang Mơ, rồi Mận,
| Trà cạn chín tách đầy.
| Ngoài kia bao nhiêu cửa,
| Tiếng tăm quẩn nơi đây.
:::

Khi mọi người tìm thấy cậu, mỗi nách cậu kẹp một gói bánh. Hai chị em chỉ giới thiệu lẫn nhau, nên có đường vào mà không có đường ra. Về lâu dài, Oliver chỉ còn ghé hai nhà ấy, và cả phần còn lại của thành phố có trọng lượng $0$.

Đó không phải là cánh cửa duy nhất gây rắc rối. Ông thợ sửa đồng hồ để phiếu trắng, vì ông không giới thiệu ai bao giờ. Khách hỏi ông thì không được trả lời, đành đứng ở bậc thềm cho tới tối. Trong ma trận, đó là một cột toàn số $0$, và trọng lượng nào đến đấy thì rơi luôn ra ngoài thành phố.

| Trục trặc | Trong thành phố | Trong phép tính |
|---|---|---|
| Người không giới thiệu ai | Ông thợ sửa đồng hồ | Mỗi vòng hao đi một ít, cuối cùng mất sạch |
| Nhóm khép kín | Cô Mận và cô Mơ | Nhóm ấy gom hết trọng lượng |
| Vòng lặp | Cô Mận và cô Mơ, xét riêng hai người | Trọng lượng nhảy qua nhảy lại, không bao giờ ổn định |

Trục trặc cuối cùng chính là đồng xu hai mặt sấp ở truyện trước. Nếu bắt đầu từ nhà cô Mận, Oliver ở đó vào mọi lần ghé chẵn và không bao giờ ở đó vào lần lẻ.

![Hình 4. Ba trục trặc. Cuộc đi có thể tắc lại, có thể mắc bẫy, hoặc cứ quay vòng mãi.](figs/04-vi.svg)

## Ba viên bi đen

Giáo sư Abel chữa tất cả bằng một chiếc túi nhỏ. Ông bỏ vào đó $17$ viên bi trắng và $3$ viên bi đen. Đến mỗi nhà, Oliver nhắm mắt lấy ra một viên, xem màu rồi bỏ lại vào túi. Bi trắng thì cậu đi theo lời giới thiệu như trước. Bi đen thì cậu bỏ qua mọi lời giới thiệu, mở danh sách tất cả mọi người trong thành phố và chọn bừa một nhà. Ở nhà ông thợ sửa đồng hồ thì khỏi cần bốc bi, lúc nào cậu cũng dùng danh sách.

Vậy với khả năng $\alpha=\tfrac{17}{20}=0{,}85$ cậu đi theo lời giới thiệu, còn với khả năng $0{,}15$ cậu nhảy đi nơi khác. Nếu thành phố có $n$ người, bảng mới là

$$G=\alpha M+(1-\alpha)\,\frac{J}{n},$$

trong đó $J$ là bảng toàn số $1$. Phần đầu là các lời giới thiệu. Phần sau cho mọi người cùng một con số nhỏ.

Trong $G$ không còn số $0$ nào. Từ nhà nào cũng có thể tới bất cứ nhà nào chỉ trong một bước. Chuyện ông Arthur đã cho ta biết điều đó có nghĩa gì: có đúng một trạng thái dừng, và bắt đầu từ đâu cũng tiến tới đó. Ba viên bi đen đủ chữa cả ba trục trặc, và chữa bằng cùng một lý do.

![Hình 5. Thành phố khi có hai chị em. Không có bi đen, họ lấy hết. Có bi đen, những người khác lại có mặt.](figs/05-vi.svg)

Hai chị em vẫn được nhiều hơn mức mà phần đông chúng ta muốn cho họ, $34$ và $32$ phần trăm. Mấy viên bi mở được cái bẫy, chứ không làm cho nó bé lại.

## Làm đi làm lại

Với bốn người, ta tìm trạng thái dừng bằng bút chì cũng xong. Mạng Internet có hàng triệu trang, và không ai muốn giải một triệu phương trình. May là không cần. Lúc đầu cho mọi người bằng nhau, rồi nhân với $G$ hết lần này đến lần khác, như Alice đã làm với bát đường.

| Vòng | Nhà thiên văn | Thợ bánh | Thuyền trưởng | Bác sĩ |
|---:|---:|---:|---:|---:|
| 0 | 25,0 | 25,0 | 25,0 | 25,0 |
| 1 | 25,0 | 14,4 | 25,0 | 35,6 |
| 2 | 25,0 | 14,4 | 34,0 | 26,6 |
| 5 | 26,2 | 14,9 | 29,1 | 29,9 |
| 10 | 28,1 | 15,4 | 28,1 | 28,3 |
| 20 | 27,7 | 15,5 | 28,2 | 28,7 |
| 40 | 27,7 | 15,5 | 28,1 | 28,7 |

Các con số tính bằng phần trăm. Cách này gọi là **phương pháp lũy thừa**. Mỗi vòng tốn rất ít công, vì chỉ cần đi một lượt theo các mũi tên rồi cộng thêm cho mọi người cùng một số nhỏ.

Bao nhiêu vòng thì đủ? Cứ mỗi vòng, $15$ phần trăm trọng lượng được rải giống hệt nhau cho mọi cách bắt đầu, nên sai số còn lại không quá $85$ phần trăm của vòng trước. Con số ấy chính là $\alpha$. Bỏ thêm bi đen thì nhanh hơn. Nhưng khi đó Oliver ít nghe lời giới thiệu hơn, và nếu trong túi toàn bi đen thì ai cũng nổi tiếng như ai.

![Hình 6. Càng nhiều bi trắng, lời giới thiệu càng được nghe rõ, nhưng điểm xuất phát càng lâu bị quên.](figs/06-vi.svg)

| $\alpha$ | Thứ hạng cho biết điều gì | Số vòng để điểm xuất phát còn ảnh hưởng dưới một phần triệu |
|---:|---|---:|
| 0 | Ai cũng bằng ai | 1 |
| 0,5 | Lời giới thiệu, nhưng nghe hơi nhỏ | 20 |
| 0,85 | Mức hay dùng | 86 |
| 0,99 | Gần như chỉ có lời giới thiệu | 1375 |

## Trang nhất

Nửa đêm, bà Eleanor trở lại với câu hỏi ban đầu. Bác sĩ đã tẩy dòng bút chì, hai chị em được để yên uống trà, và bà tính cho bốn người lúc đầu cùng với mười hai người anh em họ, tất cả là mười sáu người. Trong mười bảy lá phiếu, thợ bánh có mười ba. Trong bốn người, bác đứng cuối.

![Hình 7. Một cuộc bình chọn, hai cách đếm. Không ai giới thiệu mấy người anh em họ, nên lời giới thiệu của họ gần như không có trọng lượng.](figs/07-vi.svg)

Họ cũng giúp được bác một chút, từ $15{,}5$ lên $19{,}2$ phần trăm, vì thỉnh thoảng bi đen lại đưa Oliver đến nhà một người trong bọn họ. Nhưng thợ bánh giới thiệu bác sĩ, nên được giúp bao nhiêu bác chuyển đi gần hết bấy nhiêu. Dù có mười hai hay một trăm người anh em họ, bác sĩ vẫn đứng trên.

Thợ bánh nhìn bảng tính một lúc rồi hỏi: nếu bác giới thiệu một người anh em họ thì sao? Khi ấy hai người thành một cặp như cô Mận với cô Mơ, và bác sẽ thắng. Vậy cách tính này vẫn có thể bị một nhóm khép kín đánh lừa, và ai dùng nó thì phải để mắt tới những nhóm như thế. Còn một điều nữa nó không làm được. Nó cho biết ai được giới thiệu, chứ không cho biết ai giỏi. Một trang web đứng đầu vẫn có thể viết sai.

## Con đường đã đi

![Hình 8. Từ một chồng phiếu đến một bảng xếp hạng. Nhờ bước nhảy mà chắc chắn có câu trả lời.](figs/08-vi.svg)

Năm giờ sáng báo ra. Bác sĩ được lên trang nhất và chẳng lấy gì làm vui. Cuối trang có in một bài thơ nhỏ:

::: {.verse}
**Công thức của tiếng tăm**

| Ban đầu ai cũng như ai,
| Tiếng tăm chia đúng, không sai phần nào.
| Kể tên mấy bạn thì trao
| Bấy nhiêu phần nhỏ, gửi vào tận tay.
| Gặp người ngậm miệng cả ngày,
| Thì chia cả phố, kẻo bay mất phần.
| Gặp hai người cứ xoay vần,
| Bi đen ba hạt, nhảy gần nhảy xa.
| Cứ chia, chia nữa, chia ra,
| Đến khi con số cả nhà đứng yên.
:::

Bác thợ in định in kèm hình vẽ của Alice, nhưng trong hộp chữ chỉ có những nét thẳng, không có đầu mũi tên. Thành thử hình in ra cho biết ai nối với ai, mà không cho biết theo chiều nào. Một kỹ sư trẻ mua tờ báo, tưởng đó là bản đồ những cây cầu và thích lắm. Một tấm bản đồ chỉ có chấm và nét thì kể được những gì?

## Bí mật toán học

> **Ma trận liên kết $M$:** nếu người $j$ giới thiệu $d_j$ người thì cột $j$ có số $1/d_j$ ở hàng của mỗi người ấy và số $0$ ở các hàng khác. Nếu $d_j=0$ thì cả cột là $1/n$.
>
> **Ma trận có bước nhảy:** $G=\alpha M+(1-\alpha)J/n$ với $0<\alpha<1$, trong đó $J$ là ma trận $n\times n$ toàn số $1$.
>
> **PageRank:** vector xác suất duy nhất $\mathbf r$ thỏa mãn $G\mathbf r=\mathbf r$, tức là $\mathbf r=\alpha M\mathbf r+\dfrac{1-\alpha}{n}\mathbf 1$.
>
> **Phương pháp lũy thừa:** $\mathbf r_{k+1}=\alpha M\mathbf r_k+\dfrac{1-\alpha}{n}\mathbf 1$. Sau $k$ vòng, tổng các sai số không vượt quá $\alpha^k$ lần tổng các sai số lúc đầu.

Ký hiệu $\mathbf 1$ là một cột toàn số $1$, nên số hạng cuối cho mọi người cùng một phần. Viết gọn được như vậy vì các số trong $\mathbf r$ cộng lại bằng $1$. Nói theo chương trước, $\mathbf r$ là vector riêng của $G$ ứng với trị riêng $1$, còn mọi trị riêng khác có độ lớn không quá $\alpha$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trọng lượng của lời giới thiệu | Nửa phần của nhà thiên văn, trọn phần của bác sĩ | Đếm xem ai giới thiệu, chứ không chỉ bao nhiêu người |
| PageRank là trạng thái dừng | Vòng tròn với 2, 1, 2, 2 | Hiểu được một định nghĩa đi vòng tròn |
| Người lướt web ngẫu nhiên | Oliver đứng trước một cánh cửa | Xem thứ hạng như tỉ lệ số lần ghé |
| Nhóm khép kín, người im lặng, vòng lặp | Hai chị em và chín tách trà | Biết cuộc đi không có bước nhảy hỏng ở đâu |
| Hệ số $\alpha$ | Chiếc túi có ba viên bi đen | Bắt đầu từ đâu cũng ra một câu trả lời |
| Phương pháp lũy thừa | Bảng số có những hàng thôi không đổi | Xếp hạng hàng triệu trang |

## Thử nghĩ xem

1. Có người giới thiệu cùng lúc hai mươi người. Được người ấy giới thiệu có lợi hơn được một người chỉ giới thiệu hai người không?
2. Trong thành phố có bước nhảy, có ai bị hạng $0$ không?
3. Vì sao mỗi người anh em họ có viết tên thợ bánh một trăm lần thì bác cũng không được lợi gì?

::: {.answers}
**Lời giải.** 1. Còn tùy trọng lượng của người giới thiệu. Nếu hai người nặng bằng nhau thì tên trong danh sách ngắn được phần gấp mười. Nhưng một phần hai mươi của một trọng lượng rất lớn vẫn có thể hơn một nửa của một trọng lượng nhỏ. 2. Không. Bi đen mang đến cho mỗi nhà ít nhất $(1-\alpha)/n$. 3. Mỗi người chỉ có một trọng lượng để chia cho các tên trên phiếu. Viết một tên một trăm lần thì vẫn là trọn phần ấy cho một người, mà phần ấy nhỏ, vì không ai giới thiệu người viết.
:::

## Ghi chú lịch sử

**Người lướt web biết chán.** Năm 1998, Sergey Brin và Lawrence Page mô tả một cỗ máy tìm kiếm trên mạng, chứa ít nhất 24 triệu trang. Họ giải thích thứ hạng của một trang bằng hình ảnh một "người lướt web ngẫu nhiên": người ấy được cho một trang bất kỳ, cứ thế bấm vào các liên kết, nhưng rồi cũng chán và bắt đầu lại ở một trang ngẫu nhiên khác. Xác suất người ấy ghé một trang chính là PageRank của trang đó. Hệ số họ thường dùng là $0{,}85$. Chiếc túi có ba viên bi đen của Oliver mang đúng con số ấy, và làm thay việc của sự buồn chán.

*Nguồn: S. Brin và L. Page, "The Anatomy of a Large-Scale Hypertextual Web Search Engine", 1998.*

**Những đứa trẻ chọn bạn.** Vòng tròn này có trước mạng Internet khá lâu. Năm 1949, John R. Seeley xét một nhóm trẻ em, mỗi em chọn những bạn mình thích. Ông nhận thấy chỉ cộng số lần được chọn thì chưa đủ, vì như thế không biết người chọn có được yêu mến hay không. Vậy mức yêu mến dành cho một em phải phụ thuộc vào mức yêu mến dành cho những em đã chọn em ấy, cứ thế phản chiếu mãi. Ông viết điều đó thành các phương trình tuyến tính rồi giải. Năm 1976, Gabriel Pinski và Francis Narin dùng cùng vòng tròn ấy cho các tạp chí khoa học. Cũng như Alice, họ đều đếm theo trọng lượng của người chọn.

*Nguồn: M. Franceschet, "PageRank: Standing on the Shoulders of Giants", arXiv:1002.2858.*
