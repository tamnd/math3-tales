---
title: Câu hỏi không có lời đáp, hoặc có bảy
form: 2
quote: "Cháu cần số hai mươi cơ mà. Cháu bảo cái trống rồi, bảo to hẳn hoi."
by: "Oliver, lúc bốn giờ sáng"
---

Quả chuông lớn của ngọn tháp treo ở đầu một sợi dây, sợi dây quấn quanh một cái trống gỗ, còn cái trống thì kêu cót két. Ai ngủ dưới đó hai tầng ắt sẽ nhận ra. Oliver ngủ dưới đó hai tầng. Thế là một buổi tối cậu xỏ dép, cầm lọ dầu và trèo lên chỗ bác Karrdom, người trông coi mọi sợi dây trong tháp. Bác to bề ngang bao nhiêu thì chậm rãi bấy nhiêu.

Vành trống có $35$ nấc, đánh số từ $0$ đến $34$. Trước trống có tấm ván khoét một ô cửa nhỏ, và chỉ nấc nào nằm đúng ô cửa mới tra dầu được. Lúc đầu, nấc nằm ở ô cửa là nấc $0$. Kéo dây một cái thì trống quay đi $14$ nấc. Bác Karrdom áp tai vào gỗ nghe, rồi bảo chỗ gỉ nằm ở nấc $20$ và nấc $21$. Bác lấy một chiếc tất bọc quả lắc chuông lại, chúc Oliver ngủ ngon, rồi đi ngủ.

Oliver kéo để tìm nấc $20$ trước. Cậu kéo cho tới lúc trời sáng. Phải kéo mấy cái thì một nấc mới ra tới ô cửa? Và nếu đã kéo suốt cả đêm mà vẫn chưa thấy thì sao?

## Năm nấc trong ô cửa

Sáng ra, Alice bưng lên một tách trà. Cô bé hỏi cậu đã thấy những số nào, và cậu đọc vanh vách.

| Số lần kéo | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Số nấc đã quay | 0 | 14 | 28 | 42 | 56 | 70 |
| Nấc ở ô cửa | 0 | 14 | 28 | 7 | 21 | 0 |

Kéo năm cái thì trống đã quay trọn hai vòng, và mọi thứ lặp lại từ đầu. Cả đêm chỉ có $0,14,28,7$ và $21$ đi ngang qua.

![Hình 1. Cái trống có 35 nấc. Mỗi lần kéo trống quay 14 nấc. Chỉ năm nấc được đánh dấu mới có lúc ra tới ô cửa.](figs/01-vi.svg)

"Chỉ là chậm thôi," Oliver nói. "Rồi hai mươi cũng tới." Nhưng nấc $20$ sẽ không tới. Số $14$ là bội của $7$, mà một vòng trọn $35$ cũng là bội của $7$. Bắt đầu từ $0$, cứ cộng thêm mười bốn rồi bớt đi ba mươi lăm, ta chỉ gặp toàn bội của $7$. Số $20$ không nằm trong đó. Muốn đợi nấc $20$ thì có kéo một trăm năm cũng thế.

Điều Oliver đi tìm là số lần kéo $x$ sao cho $14x\equiv20\pmod{35}$. Đó gọi là một **phương trình đồng dư bậc nhất**. Số chưa biết chỉ có mặt một lần, nhân với một hệ số, không bình phương hay lũy thừa nào cao hơn. Lời đáp của một phương trình gọi là **nghiệm**, và phương trình này không có nghiệm nào.

::: {.verse}
**Nấc hai mươi**

| Cậu kéo lúc mười giờ,
| Cậu kéo khi gà gáy.
| Năm nấc cũ đi qua,
| Vẫn năm con số ấy.
|
| Mười bốn rồi hai tám,
| Số bảy, hai mươi mốt.
| Nấc hai mươi vẫn khô,
| Mặt trời lên đỏ chót.
:::

## Bảy lần nấc hai mươi mốt

Nấc $21$ đã tới sau bốn lần kéo. Sau chín lần, nấc ấy lại tới, rồi sau mười bốn lần cũng vậy. Lần nào Oliver cũng cho qua, vì cậu muốn làm việc theo đúng thứ tự. Alice vẽ cả đêm ấy lên giấy kẻ ô, mỗi lần kéo là một chấm.

![Hình 2. Mỗi chấm là một số lần kéo cùng với nấc nằm ở ô cửa lúc ấy. Ở độ cao 20 không có chấm nào, ở độ cao 21 có bảy chấm.](figs/02-vi.svg)

Sau $35$ lần kéo, trống đã quay mười bốn vòng trọn, nên ta chỉ cần xét các số $x$ từ $0$ đến $34$. Ở cái trống này, $14x\equiv21\pmod{35}$ có bảy nghiệm, cứ cách năm lần kéo lại gặp một nghiệm: $4,9,14,19,24,29,34$.

Một phương trình kiểu này có khi không có nghiệm, có khi có bảy. Liệu có khi nào có ba không? Muốn biết, ta hãy làm cho cái trống nhỏ lại. Cả $14$, $21$ và $35$ đều là bội của $7$. Vậy cứ dán bảy nấc liền nhau thành một ô rộng, và nấc đầu tiên của mỗi ô nằm ở mép trước. Các nấc mép ấy là $0,7,14,21,28$, đúng những nấc có lúc ra tới ô cửa. Nấc $20$ nằm lọt bên trong ô bắt đầu từ $14$, nên cứ khuất mãi. Bởi thế trước hết phải hỏi xem con số cần tìm có là bội của $7$ hay không. Số $21$ thì có. Khi ấy trống có $5$ ô, mỗi lần kéo quay đi $2$ ô, và ta cần tới ô số $3$.

![Hình 3. Bảy nấc gộp thành một ô. Trống lớn 35 nấc trở thành trống nhỏ 5 ô, và mỗi lần kéo quay 2 ô. Nấc 21 là mép trước của ô 3.](figs/03-vi.svg)

Với nấc $21$ thì chẳng có gì bị mất đi cả. Nói "$14x-21$ là bội của $35$" cũng như nói "$2x-3$ là bội của $5$", vì ta chia được cả đẳng thức $14x-21=35k$ cho $7$, trong đó $k$ là số vòng, rồi lại nhân với $7$ để quay về. Với năm ô thì $2$ khả nghịch, nghĩa là bước $2$ gỡ lại được, vì $2$ và $5$ không có ước chung nào ngoài $1$. Thử vài số là thấy $3$ gỡ được $2$, bởi $3\cdot2=6\equiv1$. Vậy ta nhân cả hai vế với $3$. Vế trái chỉ còn $x$, vế phải là $9$, tức là $4$. Có đúng một nghiệm:

$$14x\equiv21\pmod{35}\quad\Longleftrightarrow\quad2x\equiv3\pmod5\quad\Longleftrightarrow\quad x\equiv9\equiv4\pmod5$$

Mũi tên có hai đầu, vì bước nào cũng đi ngược lại được. Dọc đường không nghiệm nào bị mất, cũng không nghiệm giả nào lọt vào.

Một nghiệm trên năm ô nghĩa là các lần kéo thứ $4$, $4+5$, $4+10$ và cứ thế tiếp. Trong $35$ lần kéo có chỗ cho $35:5=7$ số như vậy. Thế nên mới có bảy, và ở đây không thể có ba.

Bây giờ đến quy tắc cho mọi cái trống. Giả sử trống có $n$ nấc và mỗi lần kéo quay $a$ nấc. Con số quyết định là ước chung lớn nhất $d$ của $a$ và $n$. Nếu $d$ không chia hết $b$ thì nấc $b$ chẳng bao giờ tới. Nếu $d$ chia hết $b$, ta chia cả $a$, $b$ và $n$ cho $d$. Bước mới và vòng mới không còn ước chung nào ngoài $1$, nên bước mới khả nghịch, và trên trống nhỏ $n/d$ ô có một nghiệm. Trên trống lớn thì thành $d$ nghiệm.

| Nấc cần tìm $b$ | 0 | 7 | 10 | 20 | 21 | 34 |
|---|---:|---:|---:|---:|---:|---:|
| 7 có chia hết không? | có | có | không | không | có | không |
| Số nghiệm trong 35 lần kéo | 7 | 7 | 0 | 0 | 7 | 0 |

Khi $d=1$ thì với mỗi nấc có đúng một nghiệm. Đó là chiếc giá treo áo dùng tốt trong truyện trước, mỗi móc một chiếc áo.

## Oliver chỉ chia hai trong ba số

Oliver cũng đã tính gần giống như thế trên tường, nhưng ra kết quả khác. Cậu chia $14x\equiv21$ cho $7$ và viết $2x\equiv3\pmod{35}$. Phương trình này chỉ có một nghiệm là $x=19$. Nghiệm ấy đúng, vì $14\cdot19=266=7\cdot35+21$. Nhưng sáu nghiệm kia đâu rồi?

Cậu đã để nguyên số $35$. Một khi bảy nấc đã gộp thành một ô thì vòng $35$ nấc chỉ còn là vòng $5$ ô. Chia bước đi và đích đến mà để nguyên cả vòng thì hóa ra ta đòi hỏi nhiều hơn trước, và sáu nghiệm tốt bị loại oan. Phải chia cả ba số.

Ngoài cửa hàng cũng gặp chuyện như vậy. Giả sử có người chỉ mang toàn đồng xu $14$, còn chủ hàng chỉ có tờ $35$ để trả lại. Miếng phô mai giá $21$ thì mua được: bốn đồng xu là $56$, trả lại một tờ. Còn miếng giá $20$ thì hai người có đứng đến tối cũng không xong, vì tiền trao hay tiền trả đều là bội của $7$. Ở đây mỗi đồng xu là một lần kéo, mỗi tờ tiền là một vòng trọn.

![Hình 4. Trả miếng phô mai giá 21 bằng bốn đồng xu 14, trả lại một tờ 35.](figs/04-vi.svg)

## Quả chuông có những con số lớn hơn

Quả chuông nhỏ có cái trống chia nấc dày hơn: $133$ nấc, mỗi lần kéo quay $91$ nấc, và chỗ gỉ nằm ở nấc $35$. Lần này không ai nhìn ra ngay ước chung. Alice lấy số lớn trừ bớt số nhỏ cho đến khi không trừ được nữa, rồi lại làm như thế với phần còn lại:

$$\begin{gathered}133=1\cdot91+42\\91=2\cdot42+7\\42=6\cdot7\end{gathered}$$

Số nào chia hết $133$ và $91$ thì cũng chia hết $42$, rồi chia hết $7$. Ngược lại, $7$ chia hết tất cả các số ấy. Vì thế số dư cuối cùng khác $0$ chính là ước chung lớn nhất. Cách làm này gọi là **thuật toán Euclid**. Do $7$ chia hết $35$ nên có bảy nghiệm. Chia cả ba số cho $7$, câu hỏi trở thành $13x\equiv5\pmod{19}$. Số nào gỡ được bước $13$? Alice thử $1$, $2$, rồi $3$, và $3$ là đúng, vì $39=2\cdot19+1$. Thế là $x\equiv3\cdot5=15$. Các lần kéo cần tìm là $15,34,53,72,91,110,129$. Oliver kéo mười lăm cái, và tiếng cót két im hẳn. Trong cảnh im ắng ấy mới nghe ra còn một tiếng thứ ba, nhỏ hơn nhiều.

## Một giọt dầu cho hai cái trống

Tiếng ấy từ trong góc, nơi có hai cái trống cũ, mỗi cái $11$ nấc, đứng cạnh nhau sau cùng một ô cửa. Hai sợi dây của chúng bị mắc lẫn vào nhau từ thuở nào. Kéo dây bên trái một cái thì trống thứ nhất quay $1$ nấc, trống thứ hai quay $3$ nấc. Kéo dây bên phải một cái thì hai trống quay $2$ và $4$ nấc. Chỗ gỉ nằm ở nấc $5$ của trống thứ nhất và nấc $1$ của trống thứ hai, mà trong lọ chỉ còn một giọt dầu. Phải nhỏ đúng lúc cả hai nấc cùng ra tới ô cửa. Gọi $x$ và $y$ là số lần kéo hai dây, ta có

$$x+2y\equiv5,\qquad3x+4y\equiv1\pmod{11}$$

Cứ làm như với một hệ hai phương trình thường gặp. Nhân đôi phương trình đầu được $2x+4y\equiv10$. Lấy phương trình thứ hai trừ đi, còn lại $x\equiv-9\equiv2$. Khi ấy $2y\equiv3$. Với $11$ nấc thì lấy $6$ mà gỡ số $2$, vì $12\equiv1$, nên $y\equiv18\equiv7$. Hai cái dây trái, bảy cái dây phải, một giọt dầu, và cả ngọn tháp yên tĩnh.

![Hình 5. Vòng tròn: các cặp đúng với trống thứ nhất. Ô vuông: các cặp đúng với trống thứ hai. Chỉ cặp 2 và 7 đúng với cả hai.](figs/05-vi.svg)

Có một điều phải để ý. Ta được phép nhân một phương trình đồng dư với một số khả nghịch, vì phép nhân ấy gỡ lại được. Nhân với số khác thì nghiệm giả lọt vào. Với trống $12$ nấc, $x\equiv2$ có một nghiệm. Nhân lên bốn lần thành $4x\equiv8$, và điều này đúng với cả $2,5,8$ và $11$.

## Con đường đã đi

![Hình 6. Từ một cái trống đến hai cái trống.](figs/06-vi.svg)

Nấc $20$ vẫn khô. Bác Karrdom đứng ngắm cái trống một lúc lâu trong nắng sớm, rồi nhấc tấm ván có ô cửa ra khỏi hai cây đinh, dịch sang một nấc và treo lại. Xong bác tra dầu vào nấc vừa hiện ra. "Cậu ấy đang bận với cái trống quá," bác nói với Alice, "nên bác cũng ngại nhắc tới tấm ván."

::: {.verse}
**Cả ba số**

| Bước chân với cả vòng quay
| Có chung ước số, đích này phải theo.
| Đích không chia hết, chớ leo,
| Tắt đèn đi ngủ, trăng treo ngoài thềm.
| Đích theo, chia cả ba thêm:
| Trống con một nghiệm, êm đềm nhận ra.
| Trống to, thêm nghiệm rải xa,
| Cách nhau đều đặn, đếm qua là vừa.
:::

Buổi chiều Oliver thức dậy, phía trên đầu im ắng, và cậu chẳng biết hôm nay là ngày nào. Trong tháp không treo một tờ lịch nào cả. Có hai quả chuông tự đếm lấy ngày, một quả đếm theo ba, một quả đếm theo bốn. Mỗi quả chỉ biết một số dư nhỏ. Hai mặt số nhỏ gộp lại thì biết được điều gì mà từng cái một không biết?

## Bí mật toán học

> **Phương trình đồng dư bậc nhất.** Đặt $d=\gcd(a,n)$. Phương trình $ax\equiv b\pmod n$ có nghiệm khi và chỉ khi $d$ chia hết $b$. Khi đó có đúng $d$ nghiệm modulo $n$, và hai nghiệm liền nhau cách nhau $n/d$.
>
> **Cách giải.** Tìm $d$. Nếu $d$ chia hết $b$, viết $a=da'$, $b=db'$, $n=dn'$ rồi giải $a'x\equiv b'\pmod{n'}$. Ở đây $a'$ khả nghịch, nên $x\equiv(a')^{-1}b'\pmod{n'}$. Các nghiệm modulo $n$ là $x,\ x+n',\ \dots,\ x+(d-1)n'$.
>
> **Một nghiệm.** Nếu $\gcd(a,n)=1$ thì với mỗi $b$ có đúng một nghiệm modulo $n$.
>
> **Nghiệm nguyên.** Phương trình $ax-ny=b$ có nghiệm nguyên $x$, $y$ khi và chỉ khi $\gcd(a,n)$ chia hết $b$.
>
> **Hệ phương trình.** Cho hai phương trình đồng dư modulo $n$. Nếu cộng phương trình thứ nhất vào phương trình thứ hai, hoặc trừ đi, mà *vẫn giữ phương trình thứ nhất*, thì không thêm hay mất nghiệm nào. Nhân một phương trình với một số khả nghịch cũng vậy. Hệ $ax+by\equiv e$, $cx+dy\equiv f$ có đúng một nghiệm khi $ad-bc$ khả nghịch. Với hai cái trống, $1\cdot4-2\cdot3=-2$ khả nghịch modulo $11$.

Cách đọc các ký hiệu: $a'$ đọc là "a phẩy", đó chỉ là một chữ khác, dấu phẩy nhắc ta rằng số này lấy từ $a$ mà ra. $(a')^{-1}$ là nghịch đảo của $a'$ modulo $n'$, tức là số gỡ được bước $a'$. Mũi tên hai đầu $\Longleftrightarrow$ đọc là "khi và chỉ khi": từ vế này suy ra vế kia và ngược lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không có nghiệm | Oliver, chiếc tất và nấc 20 | Dừng một cuộc tìm không có hồi kết |
| $d$ nghiệm | Bảy chấm ở độ cao 21 | Biết còn thiếu bao nhiêu nghiệm |
| Chia cả ba số | Bảy nấc dán thành một ô | Làm cho bước đi khả nghịch |
| Thuật toán Euclid | Cái trống 133 nấc | Tìm ước chung của những số lớn |
| Chỉ nhân với số khả nghịch | Các nghiệm giả 5, 8 và 11 | Giữ cho hệ phương trình không sai đi |

## Thử nghĩ xem

1. Tìm mọi $x$ từ $0$ đến $29$ sao cho $12x\equiv18\pmod{30}$. Với $12x\equiv20$ thì sao?
2. Một ngọn đèn cứ $10$ phút lại nháy một lần, lần đầu vào đúng nửa đêm. Có khi nào đồng hồ chỉ một giờ nào đó $6$ phút mà đèn nháy không? Còn một giờ nào đó $20$ phút?
3. Một cái trống có $14$ nấc, mỗi lần kéo quay $9$ nấc. Vì sao nấc nào cũng có lúc ra tới ô cửa? Phải kéo mấy cái để có nấc $5$?

::: {.answers}
**Lời giải.** 1. Ước chung lớn nhất của $12$ và $30$ là $6$. Số ấy chia hết $18$ nên có sáu nghiệm: từ $2x\equiv3\pmod5$ được $x\equiv4\pmod5$, đó là $4,9,14,19,24,29$. Còn $20$ không phải bội của $6$, nên khi ấy không có $x$ nào. 2. Câu hỏi là $10x\equiv6\pmod{60}$. Ước chung lớn nhất là $10$, không chia hết $6$, vậy là không bao giờ. Nhưng $10$ chia hết $20$, nên giờ nào đèn cũng nháy lúc $20$ phút. 3. Hai số $9$ và $14$ không có ước chung nào ngoài $1$. Lấy $11$ mà gỡ bước $9$, vì $99=7\cdot14+1$. Do đó $x\equiv11\cdot5=55\equiv13$. Phải kéo $13$ cái.
:::

## Ghi chú lịch sử

**Phép nghiền vụn.** Aryabhata viết xong cuốn *Aryabhatiya* vào năm 499 ở Ấn Độ. Trong sách có một phương pháp tìm các số nguyên $x$ và $y$ thỏa mãn những phương trình như $by=ax+c$, tức là chuyện cửa hàng với đồng xu và tờ tiền ở trên. Phương pháp ấy tên là *kuttaka*, nghĩa là nghiền vụn. Người ta chia bài toán thành những bài toán mới, trong đó các số đứng trước $x$ và $y$ cứ nhỏ dần đi. Về thực chất, đó là thuật toán Euclid. Những phương trình như vậy nảy sinh từ thiên văn học, khi người ta muốn biết chu kỳ của các hành tinh.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Aryabhata the Elder", MacTutor History of Mathematics Archive.*
