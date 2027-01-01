---
title: Những vạch khắc trên tường
form: 2
quote: "Tôi đếm hai lần, mất hai buổi chiều, được ba kết quả."
by: "Người giữ sổ trước thời bác thợ đá"
---

Chưa ai bắt được bác thợ đá khắc sai một vạch nào, vì cũng chưa ai đếm nổi có bao nhiêu vạch. Cứ mỗi viên đá vào kho, bác khắc một vạch lên bức tường phía trong. Đến giờ vạch đã kéo từ cửa ra vào tới cửa sổ.

Bức tường mới cạnh cổng cần tám hàng, mỗi hàng $25$ viên, tức là $200$ viên. Trong kho có đủ chừng ấy không? Alice cầm viên phấn đi vào trước. Lúc ra, cô bé đã lau sạch tường, rồi đến lượt Oliver mang phấn vào. Cuối cùng trên cửa có hai tờ phiếu.

Phiếu của Alice ghi $200$. Phiếu của Oliver ghi $148$.

"Mất trộm năm mươi hai viên rồi," giáo sư Abel nói.

Ai trong hai người đã đếm sai? Hay chuyện này còn cách giải thích nào khác?

![Hình 1. Những vạch khắc: mỗi viên đá một vạch. Có tất cả bao nhiêu vạch?](figs/01-vi.svg)

::: {.verse}
**Năm mươi hai viên đá**

| Mất năm mươi mấy viên rồi!
| Tên nào vác nổi, chắc ngồi rên la.
| Soi đèn khắp giếng, khắp nhà,
| Đá còn nguyên đó, thật thà nằm yên.
:::

## Gói, rồi gói của những gói

Từng ấy vạch mà đếm từng vạch một thì rất dễ lạc. Vì thế cả hai đều khoanh vòng bằng phấn, và từ đây mỗi người đi một ngả. Alice cứ $10$ vạch thì khoanh một vòng, cứ mười vòng lại khoanh một vòng lớn. Oliver thì cứ $12$ vạch khoanh một vòng, vì mỏ đá bán đá theo tá, và cứ mười hai vòng lại khoanh một vòng lớn.

Xong đâu đấy, mỗi người ghi số lượng từng loại, từ lớn đến nhỏ.

| | Vòng lớn | Vòng nhỏ | Vạch rời | Phiếu |
|---|---:|---:|---:|---|
| Alice, theo chục | $2$ | $0$ | $0$ | $200$ |
| Oliver, theo tá | $1$ | $4$ | $8$ | $148$ |

Vòng lớn của Alice chứa $10\cdot10=100$ vạch. Vòng lớn của Oliver chứa $12\cdot12=144$ vạch. Vậy phiếu của cậu nói rằng

$$1\cdot144+4\cdot12+8=144+48+8=200.$$

Chẳng viên đá nào mất cả. **Con số là chính đống đá, còn các chữ số chỉ là một cách ghi.** Cả hai cách ghi đều đúng, chỉ có điều gói theo hai kiểu, mà không phiếu nào nói rõ là kiểu gì.

![Hình 2. Vẫn 200 vạch ấy. Bên trái gói theo chục, bên phải gói theo tá.](figs/02-vi.svg)

Số vạch trong một vòng nhỏ gọi là **cơ số**, còn các ký hiệu gọi là **chữ số**. Khi cần phân biệt, người ta viết cơ số nhỏ xuống phía sau: $200=(148)_{12}$. Phiếu của Oliver viết theo hệ cơ số 12, phiếu của Alice theo **hệ thập phân**, tức cơ số mười. Cơ số mười thì bỏ qua không viết, vì hầu hết mọi người có mười ngón tay và cho rằng như thế là đủ hiểu.

Có hai điều phải nhớ. Điều thứ nhất, chữ số nào cũng nhỏ hơn cơ số. Nếu còn lẻ mười hai vạch thì đã khoanh được thêm một vòng rồi. Bởi vậy khi đếm theo tá, ta cần một ký hiệu cho mười và một ký hiệu cho mười một, thường dùng $A$ và $B$. Điều thứ hai, chỗ trống cũng phải viết ra. Trong số $200$ của Alice, ngoài hai vòng lớn không còn vòng nhỏ nào, cũng không còn vạch rời nào. Bỏ hai chữ số 0 đi thì cô chỉ còn $2$ viên đá.

## Cái bãi có 841 viên đá

Bác thợ không thích ai vẽ phấn lên tường của mình. Liệu có đi từ $200$ đến $148$ mà không phải khoanh vòng không? Có, và đồ nghề thì đã sẵn từ truyện 8.3. Vòng mười hai vạch cũng là xe chở mười hai viên. Vậy ta chia:

$$200=16\cdot12+8$$

Có $16$ vòng đầy, còn lẻ $8$ vạch. Số $8$ ấy là các vạch rời, nên là chữ số **cuối cùng**. Tiếp theo, gói $16$ vòng này đúng như thế, rồi lại gói những gì vừa nhận được:

| Phép chia | Số gói đầy | Số dư | Là chữ số của |
|---:|---:|---:|---|
| $200$ chia $12$ | $16$ | $8$ | các vạch rời |
| $16$ chia $12$ | $1$ | $4$ | các vòng $12$ vạch |
| $1$ chia $12$ | $0$ | $1$ | các vòng lớn $144$ vạch |

Khi không còn gì để gói thì dừng. Oliver làm bài này ngay trên cửa, được số dư nào cậu viết luôn số ấy, từ trái sang phải, nên trên cửa hiện ra $841$. Đọc theo tá, đó là $8\cdot144+4\cdot12+1=1201$. Bác thợ đá giàu được đúng nửa phút. Bác có thêm $1001$ viên đá không hề tồn tại.

Số dư đầu tiên là chữ số cuối cùng. Phép chia lấy ra thứ nhỏ trước, còn chữ viết thì đặt thứ lớn lên đầu. Vì thế phải **điền từ phải sang trái**.

![Hình 3. Số dư lần lượt là 8, 4, 1. Viết từ phải sang trái thì được 148, viết từ trái sang phải thì được 841.](figs/03-vi.svg)

Đường về còn ngắn hơn. Bắt đầu từ bên trái, với số $1$. Một vòng lớn là $12$ vòng nhỏ, thêm $4$ vòng nữa là $1\cdot12+4=16$. Từng ấy vòng là $16\cdot12$ vạch, thêm $8$ vạch rời nữa là $200$. Ta gặp lại đúng những số lúc nãy, theo thứ tự ngược lại: $1$, $16$, $200$. Chỉ cần nhớ "nhân với cơ số, cộng chữ số tiếp theo". Chẳng cần biết vòng lớn chứa $144$ vạch.

![Hình 4. Sang trái thì chia. Sang phải thì nhân mười hai rồi cộng chữ số. Cả hai lượt đều đi qua những số ấy.](figs/04-vi.svg)

## Mỗi số chỉ có một cách viết

Đến đây có một điều đáng ngờ. Alice và Oliver có hai tờ phiếu khác nhau cho cùng một đống đá. Liệu có khi nào hai người cùng đếm theo tá, cùng làm đúng cách, mà lại ra các chữ số khác nhau không?

Không thể, và lý do vẫn nằm ở truyện 8.3. Đếm theo tá thì cuối cùng ai cũng phải nói: có chừng này vòng đầy, và chừng này vạch rời, chưa đủ mười hai. Đó là một tờ phiếu xếp xe, mà phiếu như thế chỉ có một. Vậy chữ số cuối cùng chỉ có thể là một số, và số vòng cũng thế. Các chữ số còn lại, đứng cùng nhau, chính là cách viết của số vòng. Số vòng nhỏ hơn số ban đầu, và không âm. Với số vòng, mọi chuyện lặp lại: chữ số cuối cũng chỉ có một, rồi tiếp tục như thế. Một dãy số nguyên không âm cứ nhỏ dần thì sau hữu hạn bước sẽ về $0$. Đến lúc đó, không còn chữ số nào có thể khác đi.

Cũng những bước ấy cho thấy lúc nào cũng có một cách viết, vì lúc nào cũng chia được. Vậy **trong mỗi cơ số, mỗi số nguyên từ $1$ trở lên có đúng một dãy chữ số**. Ở Chương 7, cách chứng minh này mang tên quy nạp mạnh. Ta chỉ ra rằng: nếu điều ấy đúng cho mọi số nhỏ hơn thì cũng đúng cho số đang xét. Ở đây số nhỏ hơn là số vòng, chẳng hạn $16$ với đống $200$ viên.

Không điều kiện nào ở đây là thừa. Nếu cho phép chữ số quá lớn, một đống đá sẽ có hai cách viết, vì $16$ vòng và $8$ vạch cũng là $200$. Nếu cho phép chữ số 0 đứng đầu, ta sẽ có $148$, $0148$ rồi $00148$. Còn cơ số thì phải từ $2$ trở lên. Khoanh mỗi vòng một vạch thì có bao nhiêu vạch sẽ có bấy nhiêu vòng, chẳng có gì nhỏ đi. Đó chính là thứ đang nằm trên tường của bác thợ đá.

## Phải viết dài bao nhiêu?

Vậy cơ số được phép nhỏ đến đâu? Máy tính dùng cơ số nhỏ nhất, là $2$. Cách viết ấy gọi là hệ nhị phân. Máy chỉ có hai chữ số $0$ và $1$, theo cách hiểu của máy là "không có điện" và "có điện". Các gói chứa $1,2,4,8,16$ vạch và tiếp tục, gói sau gấp đôi gói trước.

![Hình 5. Số 200 trong cơ số 2: một gói 128, một gói 64 và một gói 8. Gói nào trống thì viết 0.](figs/05-vi.svg)

| Cơ số | Số $200$ | Số chữ số | Vì sao từng ấy |
|---:|---|---:|---|
| $12$ | $148$ | $3$ | $144\le200<1728$ |
| $10$ | $200$ | $3$ | $100\le200<1000$ |
| $3$ | $21102$ | $5$ | $81\le200<243$ |
| $2$ | $11001000$ | $8$ | $128\le200<256$ |

Cột cuối cho biết cách tìm độ dài mà khỏi phải chia. Chữ số đầu tiên ứng với gói lớn nhất chưa vượt quá đống đá. Với cơ số $2$, đó là gói $128$, vì gói sau là $256$ thì đã quá lớn. Từ $1,2,4,\dots$ đến $128$ có tám gói, nên có tám chữ số. Ngay cả với cơ số nhỏ nhất, dòng chữ vẫn ngắn. Trong cơ số $2$, thêm một chữ số là viết được những số lớn gấp đôi. Còn trên tường của bác thợ, thêm một vạch khắc chỉ đếm được thêm một viên.

Chữ số cuối còn cho biết một điều nữa. Trong cơ số mười, mỗi số là một bội của $10$ cộng với chữ số cuối. $2$ và $5$ đều chia hết $10$. Vậy theo truyện 8.2, chúng chia hết một số khi và chỉ khi chúng chia hết chữ số cuối của số ấy. Đếm theo tá thì đến lượt những số khác: $2$, $3$, $4$, $6$ và $12$, vì chúng chia hết $12$. Số $148$ của Oliver tận cùng là $8$. $4$ chia hết $8$, vậy $4$ chia hết đống đá. $3$ không chia hết $8$, vậy $3$ không chia hết đống đá. Còn về số $5$ thì chữ số cuối theo tá chẳng cho biết gì: $5$ chia hết $200$ mà không chia hết $8$.

## Con đường đã đi

![Hình 6. Số dư của truyện 8.3 cho ra lần lượt từng chữ số. Số dư chỉ có một, nên dãy chữ số cũng chỉ có một.](figs/06-vi.svg)

Hai tờ giấy ghi các chữ số khác nhau chưa chắc đã cãi nhau. Phải hỏi xem người ta đã gói theo mấy. Trước kia mỗi viên đá một vạch, nay mỗi cỡ gói một chữ số.

::: {.verse}
**Viết số một đống đá**

| Gói xong, phần lẻ đem ghi
| Vào ngay chỗ cuối, rồi đi gói vòng.
| Số dư kế tiếp, nhớ không,
| Đứng sang bên trái, thành dòng số kia.
|
| Lỡ tay viết ngược phiếu chia,
| Nghìn viên lẻ một đêm khuya kéo về.
:::

Bác thợ đá trát phẳng bức tường rồi khắc lên đó ba chữ số, $148$, kèm số $12$ nho nhỏ bên cạnh. Tám hàng đá xây được, vừa đủ, không thừa viên nào. Oliver tự hỏi nếu thiếu mất một viên thì sao. Với $199$ viên, cậu không tìm ra cách nào xếp thành những hàng bằng nhau, trừ khi xếp một hàng dài duy nhất, hoặc mỗi hàng một viên. Cậu tìm chưa kỹ, hay có những số nhất định không chịu chia đều?

## Bí mật toán học

> **Định nghĩa.** Cho số nguyên $b\ge2$, gọi là **cơ số**. **Biểu diễn** của $n\ge1$ trong cơ số $b$ là một đẳng thức
>
> $$n=d_k\,b^k+\dots+d_1\,b+d_0$$
>
> với các số nguyên $0\le d_i<b$ và $d_k\ne0$. Các $d_i$ là các **chữ số**, và ta viết $n=(d_k\dots d_1d_0)_b$.
>
> **Định lý.** Trong mỗi cơ số $b\ge2$, mỗi số nguyên $n\ge1$ có đúng một biểu diễn.
>
> **Tìm các chữ số.** Chia $n$ cho $b$. Số dư là $d_0$. Làm như thế với thương để được $d_1$, rồi tiếp tục, cho đến khi thương bằng $0$.
>
> **Độ dài.** $n$ có $k+1$ chữ số trong cơ số $b$ khi và chỉ khi $b^k\le n<b^{k+1}$.

Cách đọc các ký hiệu: số nhỏ viết dưới một chữ số cho biết chỗ đứng, đếm từ phải sang và bắt đầu từ $0$, nên $d_0$ là chữ số cuối. $b^k$ là cỡ của một gói: $b^0=1$ là một vạch rời, $b^1=b$ là một vòng, $b^2$ là một vòng của các vòng. $(148)_{12}$ đọc là "một bốn tám trong cơ số mười hai", vì đọc "một trăm bốn mươi tám" tức là đã hứa rằng ta gói theo chục. Số $0$ thì không có chữ số nào khác $0$ để đứng đầu, nhưng ta vẫn viết là $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cơ số và chữ số | Vòng phấn, rồi vòng của những vòng | Viết một đống lớn bằng vài ký hiệu |
| Điền số dư từ phải sang | Cánh cửa có số $841$ | Đổi từ cơ số này sang cơ số khác |
| Nhân cơ số, cộng chữ số tiếp theo | Một vòng mở ra thành mười hai | Từ các chữ số tìm lại con số |
| Chỉ có một dãy chữ số | Mỗi phép chia một tờ phiếu | Tin chắc: cùng cơ số mà khác chữ số thì khác số |

## Thử nghĩ xem

1. Viết $45$ trong cơ số $2$ thế nào? Vì sao nhìn chữ số cuối là biết số ấy chẵn hay lẻ?
2. Có người bảo $(132)_3$ là một cách viết bình thường. Sai ở đâu?
3. Cơ số nào cũng có một số được viết là $10$. Đó là số nào, và vì sao?

::: {.answers}
**Lời giải.** 1. $45=22\cdot2+1$, $22=11\cdot2+0$, $11=5\cdot2+1$, $5=2\cdot2+1$, $2=1\cdot2+0$, $1=0\cdot2+1$. Điền từ phải sang trái, ta được $(101101)_2$. Chữ số cuối là số dư khi chia cho $2$, và số dư ấy bằng $0$ khi và chỉ khi số đã cho là số chẵn. 2. Cơ số $3$ chỉ có các chữ số $0$, $1$ và $2$. Có ba vòng nhỏ thì đã phải khoanh thành một vòng lớn. Đếm lại: $9+9+2=20$, mà $20=(202)_3$. 3. Đó là chính cơ số. Viết "$10$" nghĩa là có một vòng và không có vạch rời, mà một vòng chứa bao nhiêu vạch là do cơ số định.
:::

## Ghi chú lịch sử

**Những chữ số ra đời ở một ngôi trường Bắc Cực.** Ở Kaktovik, miền bắc Alaska, người ta nói tiếng Iñupiaq, thứ tiếng đếm theo hai mươi, có thêm bậc nhỏ ở số năm. Tháng 9 năm 1994, học sinh trường Harold Kaveolook đang tìm hiểu cơ số $2$ thì nhận ra mười chữ số quen thuộc không hợp với cách đếm của mình. Ban đầu các em đặt thêm mười ký hiệu mới, nhưng khó nhớ quá. Sau đó các em làm ra những chữ số ghép bằng nét gạch, nhìn vào là thấy mấy lần năm và mấy đơn vị. Năm 2021 có đề nghị đưa các chữ số này vào Unicode, bảng ký hiệu dùng chung cho máy tính, và từ tháng 9 năm 2022 chúng đã có mặt trong đó. Trong cơ số $20$, số $2026$ chỉ có ba chữ số: $5$, $1$ và $6$.

*Nguồn: E. Marín Silva, K. Miller và C. Strand, "Unicode request for Kaktovik numerals", L2/21-058R, 29 tháng 4 năm 2021; Unicode Character Database 15.0.0, "DerivedAge.txt".*

**Cơ số sáu mươi mà thiếu số 0.** Người Babylon viết số trong cơ số $60$, chỉ dùng hai ký hiệu, một cho $1$ và một cho $10$. Suốt một thời gian dài, họ không có ký hiệu cho chỗ trống. Thế là $1$ và $60$ trông giống nhau trên phiến đất sét, người đọc phải dựa vào phần chữ xung quanh mà đoán. Mãi về sau mới có ký hiệu cho chỗ trống ở giữa một số. Ngày nay một giờ vẫn có $60$ phút, một phút vẫn có $60$ giây. Lúc một giờ đúng, đồng hồ điện tử hiện $1{:}00$, và như thế là nói được điều mà các phiến đất sét thời đầu không nói được: chỗ này trống.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Babylonian numerals", MacTutor.*
