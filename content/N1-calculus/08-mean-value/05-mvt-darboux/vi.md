---
title: Vận tốc cũng không bỏ sót gì
form: 2
quote: "Bốn mươi năm nay ngày nào tôi cũng chạy qua tấm biển ấy. Lần nào tôi cũng nhìn sang bên kia."
by: "Bác đưa thư, khi được hỏi về luật cũ"
---

Luật về số mười hai già hơn cả bà thẩm phán, và từ ngày có luật chưa một ai phải nộp tiền. Luật ghi trên một tấm biển bên đường ven hồ: ai chạy đúng mười hai kilômét một giờ thì nộp một đồng curon. Trên biển không viết "nhanh hơn mười hai", cũng không viết "chậm hơn mười hai". Đúng mười hai. Oliver thích luật này ngay, vì giữ luật chẳng tốn chút công nào. Ở cối xay cậu chạy năm kilômét một giờ, sáu phút sau, trên cầu, cậu chạy mười tám. Cả hai số cậu đều nhận. Còn số mười hai thì cậu nhảy qua, không nhắc đến.

Một vận tốc có thể đi từ năm đến mười tám mà dọc đường không có lúc nào bằng mười hai không?

![Hình 1. Ở cối xay là năm, trên cầu là mười tám. Giữa hai chỗ ấy là tấm biển.](figs/01-vi.svg)

## Như một ngọn đèn

Oliver có sẵn một ví dụ. Đèn đang tắt, rồi đèn sáng. Ở giữa chẳng có gì, không lúc nào đèn sáng một phần tư hay sáng một nửa. Vận tốc sao lại không thể như thế? Con ngựa nhỏ đã nhảy vọt một cái, cậu nói, và cú nhảy ấy đưa vận tốc từ năm lên mười tám.

Alice lắc đầu. Bản thân chiếc xe trượt không thể đi từ cối xay đến cầu mà không ngang qua tấm biển, vì vị trí của xe thay đổi không có chỗ nhảy. Đó là định lý giá trị trung gian: hàm số liên tục không bỏ sót số nào nằm giữa hai giá trị của hàm. Vậy vận tốc cũng không bỏ sót số mười hai được.

"Vận tốc có liên tục không?" bà thẩm phán hỏi. "Ai bảo đảm với cháu thế?"

Alice lật vở tìm. Chỗ nào quãng đường có vận tốc thì ở đó quãng đường liên tục. Cô chỉ tìm được có thế. Về bản thân vận tốc thì không có chữ nào. Vậy lý do của cô chưa đứng vững, và bà thẩm phán đi tìm một lý do khác.

## Chiếc xe chỉ biết chạy mười hai

Không ai thấy Oliver chạy mười hai, nên bà thẩm phán bèn nghĩ ra một chiếc xe chỉ biết chạy mười hai. Xe này qua cối xay cùng lúc với cậu, và suốt đường chạy đúng mười hai kilômét một giờ. Giờ hãy nhìn độ chênh giữa hai xe. Nếu Oliver nhanh dần đều thì cậu ở trước xe kia chừng này mét. Dấu trừ nghĩa là ở phía sau.

| Phút | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vận tốc của Oliver (km/h) | 5 | 7,2 | 9,3 | 11,5 | 13,7 | 15,8 | 18 |
| Ở trước xe kia (mét) | 0 | −98,6 | −161,1 | −187,5 | −177,8 | −131,9 | −50 |

![Hình 2. Ở trên là vận tốc của Oliver. Ở dưới là độ chênh so với chiếc xe chạy mười hai. Độ chênh thấp nhất đúng vào lúc chính Oliver chạy mười hai.](figs/02-vi.svg)

Có thể cậu chẳng hề nhanh dần đều. Không sao, vì bà thẩm phán chỉ cần hai đầu. Ở cối xay cậu chạy năm, xe kia chạy mười hai. Vậy cậu đang tụt lại, và chỉ một thoáng sau cối xay, con số ở dòng thứ hai đã xuống dưới $0$. Trên cầu cậu chạy mười tám, xe kia chạy mười hai. Vậy cậu đang đuổi theo, và một thoáng trước khi tới cầu độ chênh còn thấp hơn lúc ở trên cầu.

Độ chênh thay đổi không có chỗ nhảy, nên trong sáu phút ấy có một lúc độ chênh đạt giá trị thấp nhất. (Đây là định lý giá trị lớn nhất và nhỏ nhất ở Chương 6. Ở đây ta cũng tạm tin.) Giá trị thấp nhất không nằm ở lúc đầu, cũng không nằm ở lúc cuối. Vậy lúc ấy nằm ở giữa, là một thời điểm bên trong. Mà tại chỗ thấp nhất bên trong thì độ dốc bằng $0$. Đó là định lý Fermat, trong truyện đầu tiên của chương. Độ dốc của độ chênh là vận tốc của Oliver trừ vận tốc xe kia. Tại thời điểm ấy độ chênh không tăng cũng không giảm, tức là hai xe có cùng vận tốc. Xe kia chạy mười hai. Vậy Oliver cũng chạy mười hai.

Viết bằng ký hiệu: $f(t)$ là quãng đường, $f'(t)$ là vận tốc, và $k$ là một số nằm giữa $f'(a)$ và $f'(b)$. Độ chênh là

$$g(t)=f(t)-k\,t,\qquad g'(t)=f'(t)-k.$$

Ở một đầu $g'$ âm, ở đầu kia $g'$ dương. Vậy $g$ có giá trị thấp nhất ở bên trong, và tại đó $f'(c)=k$. (Nếu lúc đầu nhanh, lúc cuối chậm thì ta lấy giá trị cao nhất.) Đây là **định lý Darboux**: nếu hàm số có đạo hàm tại mỗi chỗ từ $a$ đến $b$ thì đạo hàm nhận mọi giá trị nằm giữa $f'(a)$ và $f'(b)$. Với Oliver đó là $7$, là $12$, là $17{,}9$ và tất cả các số khác ở giữa. Về số $20$ thì định lý im lặng. Định lý cũng không nói chỗ ấy ở đâu, hay có mấy chỗ như thế.

::: {.verse}
**Bên chiếc xe chạy đều**

| Chạy năm thì tụt lại,
| Xe kia cứ mười hai.
| Mười tám thì đuổi tới,
| Khoảng cách hết kéo dài.
|
| Có lúc tụt xa nhất,
| Độ chênh bỗng đứng yên.
| Hai xe nhanh như một:
| Đúng mười hai. Đưa tiền.
:::

Còn cú nhảy của con ngựa? Giả sử vận tốc thật sự đi từ năm lên mười tám trong đúng một thời điểm. Khi ấy đồ thị quãng đường bị gãy góc ở đó, bên trái dốc theo vận tốc năm, bên phải dốc theo vận tốc mười tám, mà chỗ gãy góc thì không có độ dốc nào cả. Định lý đòi hỏi mỗi thời điểm phải có một vận tốc. "Vậy là tại thời điểm ấy cháu không có vận tốc nào hết," bà thẩm phán nói. "Cháu có muốn khai trước tòa như thế không?" Oliver ngẫm nghĩ rồi rút lại cú nhảy.

![Hình 3. Vận tốc mà nhảy thì đồ thị quãng đường phải gãy góc. Tại chỗ gãy góc không có vận tốc.](figs/03-vi.svg)

## Cái kim không chịu đứng yên

Có đáng phải mất công thế không? Hãy tưởng tượng trên xe có một đồng hồ vận tốc, với cái kim chỉ vận tốc của từng lúc. Kim ấy chắc phải nhích từ từ, và thế thì lý do ngắn gọn của Alice là đủ rồi. Cô muốn xem có cái kim nào không chịu đứng yên không, và quả là có. Nó thuộc về một quãng đường có sóng. Hàm sin là một con sóng, cứ lên rồi xuống mãi giữa $-1$ và $1$, và ở đây ta chỉ cần biết có thế. Trong $\sin\frac1x$, khi $x$ lại gần $0$ thì các con sóng càng lúc càng sít vào nhau, vì $\frac1x$ lớn lên mãi. Bây giờ ta nhân với $x^2$ để ép sóng bẹp xuống ở gần $0$. Thế là có quãng đường $w(x)=x^2\sin\frac1x$, với $w(0)=0$.

Tại $x=0{,}1$, độ lớn của quãng đường này nhiều nhất là $0{,}01$, còn tại $x=0{,}01$ thì nhiều nhất là $0{,}0001$. Thành ra ngay cả tại $0$ cũng có độ dốc. Dây cung từ $0$ đến $x$ có hệ số góc $\frac{w(x)}x=x\sin\frac1x$. Độ lớn của số này nhiều nhất là $|x|$, nên nó dần đến $0$. Vậy $w'(0)=0$.

Ở mọi chỗ khác, các quy tắc của Chương 7 cho $w'(x)=2x\sin\frac1x-\cos\frac1x$. (Đạo hàm của sin là cosin, đạo hàm của cosin là trừ sin: điều này ta tạm tin cho đến Chương 16.) Hãy xem vài chỗ gần $0$.

| $x$ | $\frac1{20\pi}\approx0{,}01592$ | $\frac1{21\pi}\approx0{,}01516$ | $\frac1{200\pi}\approx0{,}00159$ | $\frac1{201\pi}\approx0{,}00158$ | $0$ |
|---|---:|---:|---:|---:|---:|
| Độ dốc $w'(x)$ | −1 | 1 | −1 | 1 | 0 |

Tại bốn chỗ ấy, sin bằng $0$ còn cosin bằng $1$ hoặc $-1$. Lấy $2000\pi$ và $2001\pi$ thì được thêm hai chỗ nữa, còn gần $0$ hơn, và cứ thế mãi không hết. Thế nên gần $0$ cái kim cứ đu từ $-1$ sang $1$ rồi quay lại, hết lần này đến lần khác, và không có giới hạn tại đó. Chỗ nào cũng có vận tốc, nhưng vận tốc không liên tục tại $0$. Gặp hàm này thì lý do ngắn gọn của Alice hỏng. Lý do của bà thẩm phán vẫn đứng vững, vì chỉ cần chỗ nào cũng có vận tốc. Lấy một đoạn sát $0$, ngắn bao nhiêu cũng được. Trong đoạn ấy có một chỗ độ dốc bằng $-1$ và một chỗ độ dốc bằng $1$. Vậy theo định lý Darboux, mọi độ dốc ở giữa cũng có mặt trong đoạn ấy.

![Hình 4. Bên trái là quãng đường, bị ép giữa hai parabol. Bên phải là độ dốc, cứ đu mãi giữa khoảng −1 và 1. Gần 0 các con sóng sít đến mức dính vào nhau.](figs/04-vi.svg)

## Hai đoạn đường ray

Oliver chưa chịu thua. Nếu tại một chỗ công thức này hết, công thức khác bắt đầu thì sao? Ít ra ở đó độ dốc phải nhảy được chứ. Cậu vẽ một thanh ray đi theo $x^2$ cho đến $x=1$, rồi từ đó theo $2x-1$. Bà thẩm phán đưa cậu một cái bảng để điền, có thêm hai mối nối nữa.

| Trước 1, sau 1 | Độ cao ở chỗ nối | Độ dốc gần chỗ nối | Độ dốc tại chỗ nối |
|---|---|---|---|
| $x^2$, rồi $2x-1$ | 1 và 1 | dần đến 2 và 2 | 2 |
| $x^2$, rồi $2x$ | 1 và 2 | dần đến 2 và 2 | không có, vì có bậc |
| $x^2$, rồi $x$ | 1 và 1 | dần đến 2 và 1 | không có, vì gãy góc |

![Hình 5. Ba mối nối tại chỗ 1. Chỉ ở mối thứ nhất cả độ cao lẫn độ dốc đều khớp.](figs/05-vi.svg)

Ở dòng đầu không ai phải tính dây cung nào ngay tại chỗ nối. Sao lại được phép thế? Lấy một đoạn ngắn từ $1$ đến $1{,}1$. Theo định lý giá trị trung bình, dây cung của đoạn ấy dốc bằng đường cong tại một chỗ $c$ nào đó giữa $1$ và $1{,}1$. Lấy đoạn từ $1$ đến $1{,}01$ thì lại có một chỗ như thế, lần này nằm giữa $1$ và $1{,}01$. Đoạn càng ngắn thì $c$ càng phải gần $1$. Mà gần $1$ thì mọi độ dốc đều gần $2$. Vậy hệ số góc của các dây cung dần đến $2$, và giới hạn của chúng chính là đạo hàm tại $1$. **Nếu hàm số liên tục tại một chỗ và khi ta lại gần chỗ ấy độ dốc có giới hạn, thì giới hạn này là đạo hàm tại chính chỗ ấy.** Dòng thứ hai cho thấy chữ "liên tục" dùng để làm gì. Ở đó dây cung từ $1$ đến $1{,}1$ phải trèo qua cái bậc, từ độ cao $1$ lên độ cao $2{,}2$, nên có hệ số góc $12$. Từ $1$ đến $1{,}01$ thì hệ số góc là $102$. Định lý giá trị trung bình không dùng được ở đó.

Nếu chỉ lại gần từ bên phải thì ta được độ dốc bên phải, và từ bên trái cũng tương tự.

## Ngọn đèn không làm vận tốc được

Giờ quay lại ngọn đèn. Viết $0$ cho lúc tắt, $1$ cho lúc sáng: tại mỗi thời điểm trước mười hai giờ trưa là $0$, từ mười hai giờ trưa trở đi là $1$. Có quãng đường nào nhận đúng hàm này làm vận tốc không? Theo định lý Darboux thì vận tốc ấy phải có lúc bằng $\frac12$, mà chẳng có lúc nào như thế. Vậy là không có.

Nhờ hai đoạn ray ta còn thấy được nhiều hơn. Giả sử thời điểm nào cũng có vận tốc. Khi ta lại gần một thời điểm từ bên trái mà vận tốc có giới hạn thì giới hạn này chính là vận tốc tại thời điểm đó. Từ bên phải cũng thế. Vậy hai giới hạn ấy không thể khác nhau, và không thể có cú nhảy từ giới hạn này sang giới hạn kia. Vận tốc mà không liên tục thì chỉ còn một cách: ít nhất ở một bên không có giới hạn nào cả. Cái kim ở gần $0$ chính là như thế.

Định lý này không chỉ dùng để thu tiền phạt. Một lối đi lúc đầu có độ dốc $-1$, lúc cuối có độ dốc $3$, thì ở giữa có một chỗ nằm ngang, cho dù chẳng ai biết công thức. Còn một bảng vận tốc ghi năm rồi ghi mười tám thì hoặc là có vật gì va vào xe, hoặc là xe đã chạy qua hết các số ở giữa mà không ai ghi lại.

![Hình 6. Lúc đầu đi xuống, lúc cuối đi lên. Ở giữa có một chỗ mà hòn bi có thể nằm yên.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ ngọn đèn đến đạo hàm không biết nhảy.](figs/07-vi.svg)

Vậy là một đồng curon cho đoạn từ cối xay đến cầu. Oliver đặt đồng tiền lên bàn. "Nhưng trước cửa tòa cháu đã dừng xe," bà thẩm phán nói. "Từ mười tám xuống $0$ thì lại qua mười hai một lần nữa." Cậu đặt thêm đồng thứ hai. Đến lượt bà lặng thinh. Sáng nay chính bà cũng đi xe trượt đến tòa, gần như suốt đường chạy mười bốn. Bà đặt hai đồng curon của mình cạnh hai đồng của cậu, rồi mới gạch bỏ điều luật. Đúng theo thứ tự ấy.

::: {.verse}
**Qua số mười hai**

| Ngọn đèn bật sáng tức thì,
| Kim xe đâu thể bỏ đi số nào.
| Dù rung, dù lắc ra sao,
| Lên mười tám cũng ghé vào mười hai.
| Qua rồi thì chớ kêu nài,
| Một đồng đặt xuống, chẳng ai được trừ.
:::

Ngoài kia hai chiếc xe trượt chạy ngang nhau qua một cột mốc, cuộc đua tính từ chỗ ấy. Có người chụp một tấm ảnh đúng vào thời điểm này. Trong ảnh cả hai xe đều đi được $0$ mét trong $0$ giây. Từ thời điểm đầu tiên ấy có biết được xe nào nhanh hơn, và nhanh gấp mấy lần không?

## Bí mật toán học

> **Định lý Darboux.** Cho $f$ khả vi trên $[a;b]$, tại $a$ và $b$ lấy đạo hàm một phía, và cho $k$ nằm hẳn giữa $f'(a)$ và $f'(b)$. Khi đó có một $c$ thuộc $(a;b)$ với $f'(c)=k$.
>
> **Giới hạn của đạo hàm.** Cho $f$ liên tục tại $c$ và trên một đoạn ngắn bên phải $c$, khả vi trên đoạn ngắn ấy trừ điểm $c$. Nếu $f'(x)\to L$ khi $x\to c^+$ thì đạo hàm bên phải của $f$ tại $c$ là $L$. Từ bên trái cũng vậy.
>
> **Không có chỗ nhảy.** Cho $f$ khả vi trên một khoảng mở chứa $c$. Nếu $f'$ có giới hạn một phía tại $c$ thì giới hạn này bằng $f'(c)$.

Ký hiệu $x\to c^+$ nghĩa là $x$ dần đến $c$ từ bên phải, qua những số lớn hơn $c$. Đạo hàm một phía là giới hạn hệ số góc của những dây cung chỉ nằm về một phía.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý Darboux | Đồng curon cho số mười hai | Biết một độ dốc đã xảy ra dù không ai thấy |
| Trừ đi xe chạy đều, tìm chỗ chênh thấp nhất | Chiếc xe chỉ biết chạy mười hai | Chứng minh mà không cần vận tốc liên tục |
| Đạo hàm có thể rung | Cái kim ở gần $0$ | Hiểu vì sao chứng minh không ngắn hơn được |
| Giới hạn của độ dốc là độ dốc | Hai đoạn đường ray | Tìm đạo hàm ở chỗ nối |
| Hàm có chỗ nhảy bậc thì không phải là đạo hàm | Ngọn đèn | Nhận ra những hàm số không là vận tốc của ai |

## Thử nghĩ xem

1. Một ô tô đang đứng yên, lúc sau chạy $50$, rồi lại đứng yên. Ít nhất có mấy lần xe chạy đúng $30$?
2. Độ dốc của $f$ tại $0$ là $-1$, tại $2$ là $3$, và ở giữa chỗ nào $f$ cũng có độ dốc. Hãy chứng tỏ $f$ có một điểm dừng giữa $0$ và $2$. Điểm ấy có chắc là cực tiểu địa phương không?
3. Với $f(x)=|x|^3$, độ dốc bên phải $0$ là $3x^2$, bên trái $0$ là $-3x^2$. Hãy tìm $f'(0)$ mà không tính dây cung.

::: {.answers}
**Lời giải.** 1. Ít nhất hai lần, một lần trên đường từ $0$ lên $50$ và một lần khi xuống. 2. Số $0$ nằm giữa $-1$ và $3$, nên $f'(c)=0$ với một $c$ ở giữa. Không phải điểm nào như thế cũng là cực tiểu địa phương. Nhưng chỗ thấp nhất trên $[0;2]$ không nằm ở hai đầu, giống như trong truyện, nên ít nhất một trong các điểm dừng ấy là cực tiểu địa phương. 3. $f$ liên tục tại $0$, và khi $x$ dần đến $0$ thì cả hai độ dốc đều dần đến $0$. Vậy $f'(0)=0$.
:::

## Ghi chú lịch sử

**Cái kim nhảy thật.** Ngày 14 tháng 10 năm 1947, Chuck Yeager thực hiện chuyến bay có người lái nhanh hơn âm thanh lần đầu tiên. Ngay trước đó, ở khoảng $0{,}98$ lần vận tốc âm thanh, cái kim của đồng hồ đo tỉ số này rung lên, rồi nhảy vọt ra ngoài thang đo. Máy bay đạt khoảng $1{,}06$ lần vận tốc âm thanh, ở độ cao chừng 13 000 mét. Vận tốc của máy bay có nhảy không? Nhà sử học Richard Hallion giải thích rằng cú nhảy của kim là do sóng xung kích lúc ấy vừa lướt qua mũi máy bay. Cái kim bị không khí làm nhiễu. Còn chính chiếc máy bay thì đi qua từng số ở giữa.

*Nguồn: R. P. Hallion, "On the Frontier", NASA SP-4303.*
